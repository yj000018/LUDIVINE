#!/usr/bin/env python3
"""Additive, UUID-addressed recovery of the four documented source variants."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
UUIDS = ('A900AC21-07DF-4F9F-9504-57DB47BBB8CF',
         '1538A926-0FAB-4CE5-8064-51FEC0A8315D',
         'E2206612-CC70-4A43-8A66-8BF03E479D14',
         '8B36FCBB-B464-4014-BE87-E98EC04F6E10')
EXPECTED = {'2026': '1690c4bed51dfd4f49305063ed93c2cc3a921994b106bd3799644667171b5a70',
            '2019': 'c26f0d8caad347b7626cfc3df3fcfb60dfb5b7bec9fb2b07d6b5966e109bf3f6'}
SECRET = re.compile(rb'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30,}|sk-[A-Za-z0-9_-]{40,}')


def fingerprint(data):
    return {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}


def read_stable(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError('source is not a regular file: ' + str(path))
    before = path.stat()
    data = path.read_bytes()
    after = path.stat()
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise ValueError('source changed during read: ' + str(path))
    return data


def write_once(path, data):
    """Never overwrite even a recovery artifact; identical reruns are read-only."""
    if path.is_symlink():
        raise ValueError('output symlink refused')
    for parent in path.parents:
        if parent.is_symlink():
            raise ValueError('output parent symlink refused')
    if path.exists():
        if path.read_bytes() != data:
            raise ValueError('existing output differs; choose a new recovery directory: ' + str(path))
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as stream:
        stream.write(data)


def render_rtf(data):
    result = subprocess.run(['/usr/bin/textutil', '-format', 'rtf', '-convert', 'txt',
                             '-stdin', '-stdout', '-encoding', 'UTF-8'],
                            input=data, capture_output=True, timeout=30)
    if result.returncode:
        raise ValueError('native RTF rendering failed')
    result.stdout.decode('utf-8')  # fail rather than replace invalid characters
    return result.stdout


def fence(text):
    longest = max([len(m.group()) for m in re.finditer(r'`+', text)] or [0])
    delimiter = '`' * max(3, longest + 1)
    return delimiter + 'text\n' + text + ('\n' if not text.endswith('\n') else '') + delimiter


def build(repo, output, source_roots, expected=EXPECTED, renderer=render_rtf):
    repo = repo.resolve()
    output = output.resolve()
    if not output.is_relative_to(repo / '_recovery'):
        raise ValueError('output must be a new directory beneath repository _recovery')
    if any(output.is_relative_to(root.resolve()) for root in source_roots.values()):
        raise ValueError('output must not be inside an original source package')
    manifest_path = output / 'MANIFEST.json'
    if manifest_path.exists():
        return verify(repo, output, check_originals=True, renderer=renderer)
    artifacts = []
    inputs = []
    variants = []
    binders = {}
    # Read and validate all source inputs before creating outputs.
    prepared = []
    for version, root in sorted(source_roots.items()):
        candidates = list(root.glob('*.scrivx'))
        if len(candidates) != 1:
            raise ValueError('expected exactly one source Binder for ' + version)
        data = read_stable(candidates[0])
        if hashlib.sha256(data).hexdigest() != expected[version]:
            raise ValueError('source Binder fingerprint changed for ' + version)
        xml = ET.fromstring(data)
        items = {item.get('UUID'): item for item in xml.find('Binder').iter('BinderItem')}
        binders[version] = {**fingerprint(data), 'source_path': str(candidates[0]),
                            'project_identifier': xml.get('Identifier'), 'modified': xml.get('Modified')}
        for uuid in UUIDS:
            if uuid not in items:
                raise ValueError('required source UUID missing: ' + uuid)
            folder = root / 'Files' / 'Data' / uuid
            files = []
            for path in sorted(folder.iterdir()):
                if path.is_dir():
                    raise ValueError('unexpected nested source directory')
                raw = read_stable(path)
                if SECRET.search(raw):
                    raise ValueError('sensitive source requires local quarantine: ' + uuid)
                plain = renderer(raw) if path.suffix.lower() == '.rtf' else (raw if path.suffix.lower() == '.txt' else None)
                if plain is not None:
                    plain.decode('utf-8-sig')
                    if SECRET.search(plain):
                        raise ValueError('sensitive readable projection requires local quarantine: ' + uuid)
                files.append((path, raw, plain))
            if not files:
                raise ValueError('required source payload unavailable: ' + uuid + ' / ' + version)
            prepared.append((version, uuid, items[uuid].findtext('Title') or '', files))

    def put(relative, data, kind):
        write_once(output / relative, data)
        artifacts.append({'path': str((output / relative).relative_to(repo)), 'kind': kind, **fingerprint(data)})

    for version, uuid, title, files in prepared:
        prefix = Path(uuid) / version
        sections = [f'# Source {uuid} — {version}', '',
                    'Référence récupérée, dérivation technique ; aucun arbitrage éditorial.', '',
                    'Titre natif : ' + json.dumps(title, ensure_ascii=False), '',
                    'Le RTF brut conserve les attributs originaux. Le rendu ci-dessous couvre uniquement le texte lisible.', '']
        variant = {'uuid': uuid, 'version': version, 'native_title': title,
                   'path': str((output / prefix / 'README.md').relative_to(repo)), 'source_files': []}
        for path, raw, plain in files:
            raw_relative = prefix / 'source' / path.name
            put(raw_relative, raw, 'raw_source_copy')
            input_row = {'uuid': uuid, 'version': version, 'source_path': str(path),
                         'recovery_path': str((output / raw_relative).relative_to(repo)), **fingerprint(raw)}
            inputs.append(input_row)
            variant['source_files'].append(input_row)
            sections.extend([f'## {path.name}', '', f'[Octets source](source/{path.name})', '',
                             '`SHA-256 : ' + input_row['sha256'] + '`', ''])
            if plain is not None:
                plain_name = path.stem + '.txt'
                readable_relative = prefix / 'readable' / plain_name
                put(readable_relative, plain, 'readable_text_projection')
                sections.extend([f'[Texte UTF-8](readable/{plain_name})', '', fence(plain.decode('utf-8-sig')), ''])
                input_row['readable_path'] = str((output / readable_relative).relative_to(repo))
                input_row['readable_sha256'] = fingerprint(plain)['sha256']
                input_row['render_method'] = 'macOS textutil stdin/stdout' if path.suffix.lower() == '.rtf' else 'verbatim native TXT bytes'
        put(prefix / 'README.md', ('\n'.join(sections) + '\n').encode(), 'version_reading_view')
        variants.append(variant)
    overview = ['# Variantes des collisions LUDIVINE', '',
                'Quatre UUID, deux versions sources. Les fichiers de travail existants restent intacts.', '',
                'Les variantes sont distinctes par UUID, sans fusion, déduplication ou choix de canon.', '']
    for uuid in UUIDS:
        links = f'# {uuid}\n\n[Version native 2026](2026/README.md) · [Version native 2019](2019/README.md)\n'
        put(Path(uuid) / 'README.md', links.encode(), 'uuid_navigation')
        overview.append(f'- [{uuid}]({uuid}/README.md)')
    overview.extend(['', 'Ce dossier résout la collision d’adressage dans la couche de récupération.',
                     'La fidélité de toutes les conversions historiques et le canon éditorial restent séparés.'])
    put(Path('INDEX.md'), ('\n'.join(overview) + '\n').encode(), 'recovery_entrypoint')
    manifest = {'schema_version': 1, 'scope': 'Only the four documented collision UUIDs; current 2026 and targeted 2019 variants.',
                'source_binders': binders, 'variants': variants, 'inputs': inputs, 'artifacts': artifacts,
                'renderer': {'name': 'macOS textutil', 'io': 'stdin/stdout only', 'rich_formatting_certified': False},
                'historical_extraction_proven': False, 'creative_capital_completeness_certified': False}
    write_once(manifest_path, (json.dumps(manifest, ensure_ascii=False, indent=2) + '\n').encode())
    return verify(repo, output, check_originals=True, renderer=renderer)


def verify(repo, output, check_originals=False, renderer=render_rtf):
    repo, output = repo.resolve(), output.resolve()
    if not output.is_relative_to(repo / '_recovery'):
        raise ValueError('recovery directory must be inside _recovery')
    manifest = json.loads((output / 'MANIFEST.json').read_text())
    seen = set()
    for row in manifest['artifacts']:
        path = repo / row['path']
        if not path.resolve().is_relative_to(output) or path.is_symlink() or row['path'] in seen:
            raise ValueError('unsafe or duplicate recovery artifact path')
        seen.add(row['path'])
        data = read_stable(path)
        if fingerprint(data) != {'bytes': row['bytes'], 'sha256': row['sha256']}:
            raise ValueError('recovery artifact altered: ' + row['path'])
    if {(v['uuid'], v['version']) for v in manifest['variants']} != {(u, y) for u in UUIDS for y in ['2019', '2026']}:
        raise ValueError('one or more UUID/version variants missing')
    if check_originals:
        for version, binder in manifest['source_binders'].items():
            if fingerprint(read_stable(Path(binder['source_path']))) != {'bytes': binder['bytes'], 'sha256': binder['sha256']}:
                raise ValueError('original Binder changed: ' + version)
    rendered = 0
    for row in manifest['inputs']:
        copied = read_stable(repo / row['recovery_path'])
        if fingerprint(copied) != {'bytes': row['bytes'], 'sha256': row['sha256']}:
            raise ValueError('raw copy altered')
        if check_originals and read_stable(Path(row['source_path'])) != copied:
            raise ValueError('raw copy differs from original source')
        if 'readable_path' in row:
            readable = read_stable(repo / row['readable_path'])
            expected = renderer(copied) if row['source_path'].lower().endswith('.rtf') else copied
            if readable != expected:
                raise ValueError('readable text differs from its raw derivation')
            rendered += 1
    return {'variants': len(manifest['variants']), 'source_copies': len(manifest['inputs']),
            'readable_projections_verified': rendered, 'artifacts_verified': len(manifest['artifacts']),
            'originals_compared': check_originals, 'historical_extraction_proven': False,
            'creative_capital_completeness_certified': False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['build', 'verify'])
    parser.add_argument('--current-source', type=Path)
    parser.add_argument('--older-source', type=Path)
    parser.add_argument('--output', type=Path, default=REPO / '_recovery' / 'collisions')
    parser.add_argument('--check-originals', action='store_true')
    args = parser.parse_args()
    try:
        if args.action == 'build':
            if not args.current_source or not args.older_source:
                raise ValueError('build requires both original source roots')
            result = build(REPO, args.output, {'2026': args.current_source, '2019': args.older_source})
        else:
            result = verify(REPO, args.output, args.check_originals)
        print(json.dumps(result, ensure_ascii=False))
        return 0
    except (OSError, ValueError, KeyError, TypeError, ET.ParseError, subprocess.TimeoutExpired) as error:
        print('Recovery verification failed: ' + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
