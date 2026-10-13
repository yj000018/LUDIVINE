#!/usr/bin/env python3
"""Read-only classifications and byte-exact extraction for bounded residuals."""
import difflib
import array
import math
import re
import unicodedata


def normalized(text):
    return ' '.join(unicodedata.normalize('NFC', text).split())


def group_end(raw, start):
    if raw[start:start+1] != b'{':
        raise ValueError('RTF group start expected')
    depth = 0
    i = start
    while i < len(raw):
        c = raw[i]
        if c == 92:
            if raw[i+1:i+4] == b'bin':
                raise ValueError('binary RTF group unsupported; retain raw source')
            if raw[i+1:i+2] in (b'{', b'}', b'\\'):
                i += 2
                continue
        if c == 123:
            depth += 1
        elif c == 125:
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    raise ValueError('unclosed RTF group')


def embedded_payloads(raw):
    """Only supported hex pict/PDF groups; retain exact source offsets."""
    rows = []
    # Accept single/doubled control slashes without rewriting a source.
    for m in re.finditer(rb'\{\\{1,2}(?:pict\b|\*\\{1,2}scrivenerpdf\d*\b)', raw):
        start = m.start()
        end = group_end(raw, start)
        cursor = start + 1
        limit = end - 1
        while cursor < limit:
            header = re.match(rb'(?:\\{1,2}\*|\\{1,2}[A-Za-z]+-?\d* ?|\s)+', raw[cursor:end-1])
            if header:
                cursor += header.end()
            if raw[cursor:cursor+2] == b'{{':
                # Scrivener PDF payload wrapper contains a filename subgroup,
                # then the literal PDF hex bytes inside that wrapper.
                limit = group_end(raw, cursor) - 1
                cursor += 1
            if raw[cursor:cursor+1] == b'{':
                cursor = group_end(raw, cursor)
                continue
            break
        encoded = raw[cursor:limit]
        if not encoded.strip() or not re.fullmatch(rb'[0-9A-Fa-f\s]+', encoded):
            raise ValueError('unsupported non-hex embedded payload')
        payload = bytes.fromhex(encoded.decode('ascii'))
        if payload.startswith(b'%PDF-'):
            extension = 'pdf'
        elif payload.startswith(b'\x89PNG\r\n\x1a\n'):
            extension = 'png'
        elif payload.startswith(b'\xff\xd8\xff'):
            extension = 'jpg'
        else:
            raise ValueError('unknown embedded media signature')
        rows.append({'group_start': start, 'group_end': end,
                     'payload_start': cursor, 'payload_end': limit,
                     'extension': extension, 'bytes': payload})
    return rows


def classify_projection(plain, cache, raw):
    a, b = normalized(plain), normalized(cache)
    operations = []
    for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op != 'equal':
            operations.append({'operation': op, 'plain_span': [i,j], 'cache_span': [k,l],
                               'plain_fragment': a[i:j], 'cache_fragment': b[k:l]})
    insertions = ''.join(x['cache_fragment'] for x in operations)
    deletions = ''.join(x['plain_fragment'] for x in operations)
    source_objects = len(embedded_payloads(raw))
    if not operations:
        kind = 'normalized_agreement'
    elif all(x['operation']=='insert' and set(x['cache_fragment']) <= set(' #') for x in operations) and source_objects == insertions.count('#'):
        kind = 'embedded_object_placeholders_only'
    elif all(x['operation']=='insert' and set(x['cache_fragment']) <= set(' •▪◆✓◦') for x in operations) and b'\\listtext' in raw:
        kind = 'list_labels_only'
    elif deletions == '\b' and not insertions:
        kind = 'control_character_only'
    elif re.search(r'<!?\$Scr_H::\d+>', a):
        # Compare word tokens, removing only explicit Scrivener tags and observed
        # list labels. Numbers may be dropped only when the raw source has lists.
        source = re.sub(r'<!?\$Scr_H::\d+>', '', a)
        left = re.findall(r'\w+|[^\w\s]', source)
        right = re.findall(r'\w+|[^\w\s]', b)
        labels = set('•▪◆✓◦')
        if b'\\listtext' in raw:
            # Verify each remaining edit: insertion of labels or 1..4 only.
            differences = [(op,left[i:j],right[k:l]) for op,i,j,k,l in difflib.SequenceMatcher(None,left,right,autojunk=False).get_opcodes() if op!='equal']
            ok = all(op=='insert' and all(t in labels or t in {'1','2','3','4'} for t in added) for op,removed,added in differences)
        else:
            ok = left == right
        kind = 'scrivener_heading_tags_and_list_labels_only' if ok else 'unresolved_lexical_difference'
    else:
        kind = 'unresolved_lexical_difference'
    return {'classification': kind, 'operations': operations,
            'embedded_objects': source_objects, 'rich_fidelity_certified': False}


def pcm_statistics(data):
    if len(data) % 4 or not data:
        raise ValueError('empty or incomplete float32 PCM')
    samples = array.array('f')
    samples.frombytes(data)
    nonfinite = sum(not math.isfinite(value) for value in samples)
    if nonfinite:
        raise ValueError('nonfinite decoded samples')
    return {'scalar_samples': len(samples), 'nonzero_samples': sum(v != 0 for v in samples),
            'minimum': min(samples), 'maximum': max(samples), 'nonfinite_samples': nonfinite}


def lineage_keys(text):
    from compare_native_text import markdown_body
    body = markdown_body(text).lstrip()
    core = re.sub(r'^# [^\n]*\n', '', body, count=1)
    links = re.sub(r'\[\[[^\]]*\]\]', '<WIKILINK>', core)
    enriched = re.split(r'(?m)^## .*Credo associ', links)[0].rstrip()
    enriched = re.sub(r'(?m)^---\s*$', '', enriched)
    folded = ''.join(c for c in unicodedata.normalize('NFD', enriched.casefold()) if unicodedata.category(c) != 'Mn')
    return [normalized(s) for s in [body, core, links, enriched, folded]]


def word_tokens(text):
    from compare_native_text import markdown_body
    source = markdown_body(text).lstrip()
    source = re.sub(r'^# [^\n]*\n', '', source, count=1)
    source = re.split(r'(?m)^## .*Credo associ', source)[0]
    source = re.sub(r'\[\[[^\]]*\]\]', ' ', source)
    return re.findall(r'\w+', source, flags=re.UNICODE)


def main():
    import argparse
    import json
    from pathlib import Path
    from recover_collisions import fingerprint, read_stable
    p = argparse.ArgumentParser(description='Verify copied embedded payloads and recompute projection classifications, read-only.')
    p.add_argument('--root', type=Path, default=Path(__file__).resolve().parent.parent)
    a = p.parse_args(); root = a.root.resolve()
    manifest = json.loads(read_stable(root/'_recovery/native-embedded/MANIFEST.json'))
    for row in manifest['artifacts']:
        source = root/row['source_path']; copy = root/row['path']
        if not source.resolve().is_relative_to(root/'_recovery/native-references') or not copy.resolve().is_relative_to(root/'_recovery/native-embedded'):
            raise ValueError('embedded payload path escapes recovery layers')
        raw = read_stable(source)
        if fingerprint(raw) != row['source_fingerprint']:
            raise ValueError('raw source altered')
        payload = bytes.fromhex(raw[row['payload_start']:row['payload_end']].decode('ascii'))
        if payload != read_stable(copy) or fingerprint(payload) != {'bytes':row['bytes'], 'sha256':row['sha256']}:
            raise ValueError('embedded payload differs from original hex span')
    report = json.loads(read_stable(root/'_meta/PROJECTION-RESIDUAL-2026-10-13.json'))
    for row in report['classifications']:
        base = root/'_recovery/native-references'/row['uuid']
        raw = read_stable(root/row['source_path'])
        current = classify_projection((base/'readable/content.txt').read_text(), (base/'readable/content-native-cache.txt').read_text(), raw)
        for key in ['classification','operations','embedded_objects']:
            if current[key] != row[key]:
                raise ValueError('classification differs from reproducible evidence')
    print(json.dumps({'embedded_payloads_verified':len(manifest['artifacts']), 'classifications_reproduced':len(report['classifications']), 'categories':report['categories'], 'creative_capital_completeness_certified':False}))


if __name__ == '__main__':
    main()
