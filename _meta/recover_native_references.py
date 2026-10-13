#!/usr/bin/env python3
"""Preserve unresolved current-source text comparisons as additive references."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from recover_collisions import EXPECTED, UUIDS, SECRET, fence, fingerprint, read_stable, write_once

HERE=Path(__file__).resolve().parent
REPO=HERE.parent


def selected_nodes(report):
    return [n for n in report['files'] if n['uuid'] not in UUIDS and any(
        c['comparison']=='not_present_as_normalized_substring' or c.get('native_cache_comparison')=='normalized_difference'
        for c in n['components'])]


def valid_target(repo,output):
    if not output.resolve().is_relative_to(repo.resolve()/'_recovery'):
        raise ValueError('reference output must be under _recovery')


def validate_projection(raw,plain,component):
    if hashlib.sha256(raw).hexdigest()!=component['source_sha256']:
        raise ValueError('source input differs from comparison receipt')
    if hashlib.sha256(plain).hexdigest()!=component['plain_sha256']:
        raise ValueError('cached readable projection differs from comparison receipt')


def build(repo,source_root,report_path,text_cache,output):
    repo,output=repo.resolve(),output.resolve();valid_target(repo,output)
    manifest_path=output/'MANIFEST.json'
    if manifest_path.exists():return verify(repo,output,True)
    report=json.loads(read_stable(report_path))
    binder=list(source_root.glob('*.scrivx'))
    if len(binder)!=1 or fingerprint(read_stable(binder[0]))['sha256']!=EXPECTED['2026']:
        raise ValueError('native Binder differs from verified source')
    xml=ET.fromstring(read_stable(binder[0]));items={e.get('UUID'):e for e in xml.find('Binder').iter('BinderItem')}
    cache_path=source_root/'Files/search.indexes';cache_raw=read_stable(cache_path)
    if hashlib.sha256(cache_raw).hexdigest()!=report['native_cache_sha256']:
        raise ValueError('native search cache changed since comparison')
    cache={e.get('ID'):e for e in ET.fromstring(cache_raw).find('Documents')}
    nodes=selected_nodes(report);prepared=[]
    for node in nodes:
        uuid=node['uuid']
        if uuid not in items:raise ValueError('unknown source UUID')
        components=[]
        for c in node['components']:
            source=source_root/'Files/Data'/uuid/c['name']
            if source.name!=c['name'] or '/' in c['name']:raise ValueError('unsafe source component name')
            raw=read_stable(source);plain=read_stable(text_cache/uuid/(c['name']+'.txt'));validate_projection(raw,plain,c)
            tag={'content.rtf':'Text','notes.rtf':'Notes','synopsis.txt':'Synopsis'}[c['name']]
            doc=cache.get(uuid);alternate=doc.findtext(tag) if doc is not None else None
            alt=alternate.encode() if alternate is not None and c.get('native_cache_comparison')=='normalized_difference' else None
            if SECRET.search(raw) or SECRET.search(plain) or (alt is not None and SECRET.search(alt)):
                raise ValueError('sensitive source requires local quarantine: '+uuid)
            components.append((source,raw,plain,c,alt))
        prepared.append((node,components))
    artifacts=[];inputs=[];views=[]
    def put(relative,data,kind):
        write_once(output/relative,data)
        artifacts.append({'path':str((output/relative).relative_to(repo)),'kind':kind,**fingerprint(data)})
    index=['# Références natives complémentaires','','Dérivations techniques conservées pour les écarts de comparaison. Aucun choix de canon ni remplacement de note.','']
    for node,components in prepared:
        uuid=node['uuid'];title=items[uuid].findtext('Title') or ''
        lines=[f'# Source {uuid}','','Titre natif : '+json.dumps(title,ensure_ascii=False),'',
               'Référence de préservation. Les deux projections sont conservées lorsqu’elles diffèrent ; aucune ne remplace automatiquement le texte de travail.','']
        for source,raw,plain,c,alt in components:
            raw_path=Path(uuid)/'source'/source.name;plain_path=Path(uuid)/'readable'/(source.stem+'.txt')
            put(raw_path,raw,'raw_native_source');put(plain_path,plain,'readable_projection')
            inputs.append({'uuid':uuid,'source_path':str(source),'copy_path':str((output/raw_path).relative_to(repo)),
                           'readable_path':str((output/plain_path).relative_to(repo)),**fingerprint(raw),
                           'plain_sha256':c['plain_sha256'],'native_cache_comparison':c.get('native_cache_comparison')})
            lines.extend(['## '+source.name,'',f'[Source brute](source/{source.name}) · [Texte lisible](readable/{source.stem}.txt)','',
                          'Comparaison au Markdown : `'+c['comparison']+'`','',fence(plain.decode('utf-8-sig')),''])
            if alt is not None:
                alt_path=Path(uuid)/'readable'/(source.stem+'-native-cache.txt');put(alt_path,alt,'native_cache_alternate_projection')
                lines.extend(['### Autre projection du cache Scrivener','',f'[Texte du cache natif](readable/{source.stem}-native-cache.txt)','',fence(alt.decode()),''])
        view=Path(uuid)/'README.md';put(view,('\n'.join(lines)+'\n').encode(),'reference_reading_view')
        views.append({'uuid':uuid,'path':str((output/view).relative_to(repo)),'working_snapshot_path':node['snapshot_path']})
        index.append(f'- [{uuid}]({uuid}/README.md)')
    put(Path('INDEX.md'),('\n'.join(index)+'\n').encode(),'reference_entrypoint')
    manifest={'schema_version':1,'scope':'Current 2026 source nodes requiring a separate reference after plaintext comparison; four collision nodes are preserved in their own layer.',
              'source_binder':{'path':str(binder[0]),**fingerprint(read_stable(binder[0]))},
              'source_cache':{'path':str(cache_path),**fingerprint(cache_raw)},
              'comparison_receipt_sha256':fingerprint(read_stable(report_path))['sha256'],
              'inputs':inputs,'views':views,'artifacts':artifacts,'rich_fidelity_certified':False,
              'creative_capital_completeness_certified':False}
    write_once(manifest_path,(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n').encode())
    return verify(repo,output,True)


def verify(repo,output,originals=False):
    repo,output=repo.resolve(),output.resolve();valid_target(repo,output)
    manifest=json.loads(read_stable(output/'MANIFEST.json'));seen=set()
    for row in manifest['artifacts']:
        p=repo/row['path']
        if not p.resolve().is_relative_to(output) or p.is_symlink() or row['path'] in seen:raise ValueError('unsafe artifact path')
        seen.add(row['path'])
        if fingerprint(read_stable(p))!={'bytes':row['bytes'],'sha256':row['sha256']}:raise ValueError('reference artifact changed: '+row['path'])
    if len({v['uuid'] for v in manifest['views']})!=len(manifest['views']):raise ValueError('duplicate reference UUID')
    if originals:
        for name in ['source_binder','source_cache']:
            row=manifest[name]
            if fingerprint(read_stable(Path(row['path'])))!={'bytes':row['bytes'],'sha256':row['sha256']}:raise ValueError('original source changed: '+name)
    for row in manifest['inputs']:
        raw=read_stable(repo/row['copy_path']);plain=read_stable(repo/row['readable_path'])
        if fingerprint(raw)!={'bytes':row['bytes'],'sha256':row['sha256']} or hashlib.sha256(plain).hexdigest()!=row['plain_sha256']:
            raise ValueError('source copy or readable projection changed')
        if originals and read_stable(Path(row['source_path']))!=raw:raise ValueError('raw copy differs from original')
    return {'reference_nodes':len(manifest['views']),'raw_source_components':len(manifest['inputs']),
            'artifacts_verified':len(manifest['artifacts']),'originals_compared':originals,
            'rich_fidelity_certified':False,'creative_capital_completeness_certified':False}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('action',choices=['build','verify'])
    p.add_argument('--source-root',type=Path);p.add_argument('--report',type=Path,default=HERE/'CURRENT-TEXT-COMPARISON-2026-10-13.json')
    p.add_argument('--text-cache',type=Path,default=Path('/tmp/ludivine-closeout-text'))
    p.add_argument('--output',type=Path,default=REPO/'_recovery/native-references');p.add_argument('--check-originals',action='store_true');a=p.parse_args()
    try:
        if a.action=='build':
            if not a.source_root:raise ValueError('source-root required')
            result=build(REPO,a.source_root,a.report,a.text_cache,a.output)
        else:result=verify(REPO,a.output,a.check_originals)
        print(json.dumps(result));return 0
    except (OSError,ValueError,KeyError,TypeError,ET.ParseError) as e:
        print('Reference preservation failed: '+str(e),file=sys.stderr);return 1


if __name__=='__main__':sys.exit(main())
