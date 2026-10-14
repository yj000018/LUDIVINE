#!/usr/bin/env python3
"""Snapshot only the known current native source, without app settings or history acquisition."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import zipfile
from recover_collisions import EXPECTED, SECRET, fingerprint, read_stable, write_once

HERE=Path(__file__).resolve().parent
REPO=HERE.parent


def collect_data_paths(source_root):
    data_root=source_root/'Files/Data'
    for directory in (source_root,source_root/'Files',data_root):
        try:mode=directory.lstat().st_mode
        except FileNotFoundError as error:
            raise ValueError('source Files/Data directory missing; refusing an empty capture') from error
        if stat.S_ISLNK(mode):raise ValueError('source directory symlink must be accounted for explicitly')
        if not stat.S_ISDIR(mode):raise ValueError('source Files/Data requires regular directories')
    paths=[]
    pending=[data_root]
    # Path.rglob suppresses filesystem errors on recent Python versions. An
    # inaccessible subtree must fail the audit, never become an empty inventory.
    while pending:
        with os.scandir(pending.pop()) as entries:
            for entry in entries:
                mode=entry.stat(follow_symlinks=False).st_mode
                if stat.S_ISLNK(mode):raise ValueError('source symlink must be accounted for explicitly')
                if stat.S_ISDIR(mode):pending.append(Path(entry.path))
                elif stat.S_ISREG(mode):paths.append(Path(entry.path))
                else:raise ValueError('source special file must be accounted for explicitly')
    return sorted(paths)


def collect_source_paths(source_root):
    binder=list(source_root.glob('*.scrivx'))
    if len(binder)!=1:raise ValueError('expected exactly one source Binder')
    return sorted([binder[0],source_root/'Files/styles.xml',source_root/'Files/search.indexes']+collect_data_paths(source_root))


def require_private_output(repo,archive_path):
    private=repo.resolve()/'.local-preservation'
    if not archive_path.resolve().is_relative_to(private):
        raise ValueError('new private raw capture must use ignored .local-preservation storage')
    result=subprocess.run(['git','-C',str(repo),'check-ignore','--no-index','--',str(archive_path.relative_to(repo))],capture_output=True)
    if result.returncode!=0:
        raise ValueError('private raw capture destination is not confirmed ignored by Git')


def safe_name(name):
    p=Path(name)
    if p.is_absolute() or '..' in p.parts or '.git' in p.parts or '\\' in name:
        raise ValueError('unsafe archive member')


def archive_bytes(rows):
    output=io.BytesIO()
    with zipfile.ZipFile(output,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        seen=set()
        for name,data in rows:
            safe_name(name)
            if name in seen:raise ValueError('duplicate archive member')
            seen.add(name)
            info=zipfile.ZipInfo(name,date_time=(1980,1,1,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED
            info.external_attr=0o100644<<16
            z.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    return output.getvalue()


def verify(repo,receipt_path,source_root=None):
    source_data=None
    if source_root is not None:
        source_data={p.relative_to(source_root).as_posix() for p in collect_data_paths(source_root)}
    receipt=json.loads(read_stable(receipt_path));archive=repo/receipt['archive_path']
    data=read_stable(archive)
    if fingerprint(data)!=receipt['archive_fingerprint']:raise ValueError('source archive altered')
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        if len(z.namelist())!=len(set(z.namelist())):raise ValueError('duplicate ZIP members')
        if set(z.namelist())!={r['path'] for r in receipt['files']}:raise ValueError('archive coverage differs from receipt')
        for row in receipt['files']:
            safe_name(row['path']);raw=z.read(row['path'])
            if fingerprint(raw)!={'bytes':row['bytes'],'sha256':row['sha256']}:raise ValueError('native source entry changed')
            if source_root is not None and read_stable(source_root/row['path'])!=raw:raise ValueError('archive differs from original source')
        archived_data={name for name in z.namelist() if name.startswith('Files/Data/')}
        if source_data is not None:
            if source_data!=archived_data:
                missing=sorted(source_data-archived_data);extra=sorted(archived_data-source_data)
                raise ValueError('selected source coverage differs: missing='+repr(missing)+'; extra='+repr(extra))
        checksum='Files/Data/docs.checksum'
        checksum_status='included_and_entry_verified' if checksum in z.namelist() else 'not_in_archive_source_presence_unverified'
        if checksum not in z.namelist() and source_root is not None:
            checksum_status='not_in_archive_not_present_in_available_source'
    return {'native_source_files':len(receipt['files']),'raw_bytes':sum(r['bytes'] for r in receipt['files']),
            'archive_bytes':len(data),'source_originals_compared':source_root is not None,
            'selected_source_coverage':'data_namespace_and_entries_compared' if source_data is not None else 'not_checked',
            'source_checksum_status':checksum_status,
            'scope':receipt['scope'],'creative_capital_completeness_certified':False}


def build(repo,source_root,receipt_path,archive_path):
    repo=repo.absolute();receipt_path=receipt_path.absolute();archive_path=archive_path.absolute()
    require_private_output(repo,archive_path)
    if receipt_path.exists():
        existing=json.loads(read_stable(receipt_path))
        if (repo/existing['archive_path']).resolve()!=archive_path.resolve():
            raise ValueError('immutable receipt references another archive; use a new receipt path')
        return verify(repo,receipt_path,source_root)
    binder=list(source_root.glob('*.scrivx'))
    if len(binder)!=1 or fingerprint(read_stable(binder[0]))['sha256']!=EXPECTED['2026']:raise ValueError('native Binder fingerprint mismatch')
    paths=collect_source_paths(source_root)
    rows=[];prepared=[]
    for p in sorted(paths):
        raw=read_stable(p);relative=p.relative_to(source_root).as_posix();safe_name(relative)
        if SECRET.search(raw):raise ValueError('sensitive native source must remain quarantined: '+relative)
        rows.append({'path':relative,**fingerprint(raw)})
        prepared.append((relative,raw))
    data=archive_bytes(prepared)
    write_once(archive_path,data)
    checksum=next((r for r in rows if r['path']=='Files/Data/docs.checksum'),None)
    receipt={'schema_version':2,'archive_path':str(archive_path.relative_to(repo)),
             'archive_fingerprint':fingerprint(data),'source_root':str(source_root),
             'scope':'Current known 2026 Binder, all regular Files/Data files including docs.checksum when present, styles and search cache only. Settings, QuickLook and other projects explicitly excluded.',
             'storage_policy':'ignored_local_private_capture_not_for_Git',
             'source_checksum':checksum or {'path':'Files/Data/docs.checksum','status':'absent_in_source_at_capture'},
             'archive_is_new_preservation_capture':True,'historical_extraction_archive':False,
             'source_binder_sha256':EXPECTED['2026'],'files':rows,'creative_capital_completeness_certified':False}
    write_once(receipt_path,(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n').encode())
    return verify(repo,receipt_path,source_root)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('action',choices=['build','verify']);p.add_argument('--source-root',type=Path)
    p.add_argument('--receipt',type=Path,default=HERE/'NATIVE-ARCHIVE-2026-10-13.json')
    p.add_argument('--archive',type=Path,default=REPO/'_recovery/native-source-2026-10-13.zip');a=p.parse_args()
    try:
        if a.action=='build':
            if not a.source_root:raise ValueError('source-root required')
            result=build(REPO,a.source_root,a.receipt,a.archive)
        else:result=verify(REPO,a.receipt,a.source_root)
        print(json.dumps(result));return 0
    except (OSError,ValueError,KeyError,zipfile.BadZipFile) as e:
        print('Native archive verification failed: '+str(e),file=sys.stderr);return 1


if __name__=='__main__':sys.exit(main())
