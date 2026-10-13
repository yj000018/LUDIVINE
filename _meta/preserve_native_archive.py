#!/usr/bin/env python3
"""Snapshot only the known current native source, without app settings or history acquisition."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import sys
import zipfile
from recover_collisions import EXPECTED, SECRET, fingerprint, read_stable, write_once

HERE=Path(__file__).resolve().parent
REPO=HERE.parent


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
    return {'native_source_files':len(receipt['files']),'raw_bytes':sum(r['bytes'] for r in receipt['files']),
            'archive_bytes':len(data),'source_originals_compared':source_root is not None,
            'scope':receipt['scope'],'creative_capital_completeness_certified':False}


def build(repo,source_root,receipt_path,archive_path):
    if receipt_path.exists():return verify(repo,receipt_path,source_root)
    if not archive_path.resolve().is_relative_to((repo/'_recovery').resolve()):raise ValueError('archive must be below _recovery')
    binder=list(source_root.glob('*.scrivx'))
    if len(binder)!=1 or fingerprint(read_stable(binder[0]))['sha256']!=EXPECTED['2026']:raise ValueError('native Binder fingerprint mismatch')
    paths=[binder[0],source_root/'Files/styles.xml',source_root/'Files/search.indexes']
    paths.extend(p for p in (source_root/'Files/Data').rglob('*') if p.is_file() and p.name!='docs.checksum')
    rows=[];prepared=[]
    for p in sorted(paths):
        raw=read_stable(p);relative=p.relative_to(source_root).as_posix();safe_name(relative)
        if SECRET.search(raw):raise ValueError('sensitive native source must remain quarantined: '+relative)
        rows.append({'path':relative,**fingerprint(raw)})
        prepared.append((relative,raw))
    data=archive_bytes(prepared)
    write_once(archive_path,data)
    receipt={'schema_version':1,'archive_path':str(archive_path.relative_to(repo)),
             'archive_fingerprint':fingerprint(data),'source_root':str(source_root),
             'scope':'Current known 2026 Binder, Files/Data, styles and search cache only. No Settings, QuickLook, other native projects or global historical acquisition.',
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
