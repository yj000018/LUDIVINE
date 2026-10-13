#!/usr/bin/env python3
"""Reproduce bounded source-text comparisons without rewriting working notes."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
import hashlib
import json
from pathlib import Path
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from recover_collisions import EXPECTED, read_stable, render_rtf

HERE=Path(__file__).resolve().parent
REPO=HERE.parent


def normalized(text):return ' '.join(unicodedata.normalize('NFC',text).split())


def markdown_body(text):
    if text.startswith(('---\n','---\r\n')):
        end=re.search(r'(?m)^---\r?$',text[4:])
        if end:return text[4+end.end():]
    return text


def status(source,working):
    s=normalized(source)
    if not s:return 'empty'
    if len(s)<8:return 'short_unassessable'
    return 'normalized_substring_present' if s in normalized(working) else 'not_present_as_normalized_substring'


def compare(repo,source_root,text_cache):
    if text_cache.resolve().is_relative_to(source_root.resolve()) or text_cache.resolve().is_relative_to(repo.resolve()):
        raise ValueError('text cache must be separate from originals and repository')
    binder=list(source_root.glob('*.scrivx'))
    if len(binder)!=1 or hashlib.sha256(read_stable(binder[0])).hexdigest()!=EXPECTED['2026']:
        raise ValueError('source Binder differs from recorded current source')
    notes=json.loads((repo/'_meta/NATIVE-BINDER-RECONCILIATION-2026-10-12.json').read_text())['notes']
    cache_raw=read_stable(source_root/'Files/search.indexes')
    cache={e.get('ID'):e for e in ET.fromstring(cache_raw).find('Documents')}
    def node(n):
        folder=source_root/'Files/Data'/n['uuid'];working=markdown_body((repo/n['path']).read_text());components=[]
        for name,tag in [('content.rtf','Text'),('synopsis.txt','Synopsis'),('notes.rtf','Notes')]:
            p=folder/name
            if not p.is_file():continue
            raw=read_stable(p)
            try:
                plain=render_rtf(raw) if name.endswith('.rtf') else raw
                text=plain.decode('utf-8-sig')
            except Exception as error:
                components.append({'name':name,'source_bytes':len(raw),'source_sha256':hashlib.sha256(raw).hexdigest(),
                                   'comparison':'render_blocked','error_type':type(error).__name__})
                continue
            out=text_cache/n['uuid'];out.mkdir(parents=True,exist_ok=True)
            (out/(name+'.txt')).write_bytes(text.encode())
            document=cache.get(n['uuid']);alternate=document.findtext(tag) if document is not None else None
            cache_status='missing' if alternate is None else ('normalized_agreement' if normalized(alternate)==normalized(text) else 'normalized_difference')
            components.append({'name':name,'source_bytes':len(raw),'source_sha256':hashlib.sha256(raw).hexdigest(),
                               'plain_bytes':len(text.encode()),'plain_sha256':hashlib.sha256(text.encode()).hexdigest(),
                               'comparison':status(text,working),'native_cache_comparison':cache_status})
        return {'uuid':n['uuid'],'snapshot_path':n['path'],'native_type':n['native_type'],'title_status':n['title_status'],'components':components}
    with ThreadPoolExecutor(max_workers=2) as pool:rows=list(pool.map(node,notes))
    return {'checked_at':datetime.now(timezone.utc).isoformat(),'source_root':str(source_root),
            'method':'macOS textutil stdin/stdout; Unicode NFC and whitespace-only substring checks; independent Scrivener search-cache comparison; no source or working note writes.',
            'native_cache_sha256':hashlib.sha256(cache_raw).hexdigest(),'files':rows}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--source-root',type=Path,required=True)
    p.add_argument('--text-cache',type=Path,default=Path('/tmp/ludivine-closeout-text'))
    p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    try:
        if a.output.exists():raise ValueError('output exists; choose a new report path')
        if a.output.resolve().is_relative_to(REPO.resolve()) or a.output.resolve().is_relative_to(a.source_root.resolve()):
            raise ValueError('new comparison report must be outside originals and repository')
        report=compare(REPO,a.source_root,a.text_cache)
        with a.output.open('x') as stream:json.dump(report,stream,ensure_ascii=False,indent=2);stream.write('\n')
        counts=Counter(c['comparison'] for n in report['files'] for c in n['components'])
        print(json.dumps({'nodes':len(report['files']),'component_categories':dict(counts)}))
        return 1 if counts['render_blocked'] else 0
    except (OSError,ValueError,KeyError,ET.ParseError) as error:
        print('Native text comparison failed: '+str(error),file=sys.stderr);return 2


if __name__=='__main__':sys.exit(main())
