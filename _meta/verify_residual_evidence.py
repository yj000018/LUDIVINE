#!/usr/bin/env python3
"""Read-only checks for the bounded residual receipts and preserved variants."""
import difflib
import json
from pathlib import Path
import subprocess
import sys
from compare_native_text import markdown_body, normalized
from inspect_residuals import lineage_keys, word_tokens, pcm_statistics
from recover_collisions import fingerprint, read_stable

ROOT = Path(__file__).resolve().parent.parent


def read_json(path):
    return json.loads(read_stable(ROOT/path))


def verified_file(path, expected):
    p = ROOT/path
    if not p.resolve().is_relative_to(ROOT.resolve()):
        raise ValueError('evidence path escapes repository')
    raw = read_stable(p)
    if fingerprint(raw) != expected:
        raise ValueError('evidence file altered: '+path)
    return raw.decode('utf-8')


def verify_lineage():
    report = read_json('_meta/OUTSIDE-INDEX-RESIDUAL-2026-10-13.json')
    kinds = ['full_body_normalized_equal','leading_heading_only','heading_and_wikilink_labels_only',
             'additional_credo_navigation_section','case_or_accent_working_variant']
    for row in report['files']:
        target = verified_file(row['path'], row['fingerprint'])
        if row['classification'] in kinds:
            index = kinds.index(row['classification'])
            if not row['candidate_nodes']:
                raise ValueError('missing candidate evidence')
            for candidate in row['candidate_nodes']:
                source = verified_file(candidate['path'], candidate['snapshot_fingerprint'])
                if lineage_keys(target)[index] != lineage_keys(source)[index]:
                    raise ValueError('lineage comparison cannot be reproduced')
    erratum = read_json('_meta/OUTSIDE-INDEX-PARSER-ERRATUM-2026-10-13.json')
    notes = read_json('_meta/NATIVE-BINDER-RECONCILIATION-2026-10-12.json')['notes']
    by_uuid = {n['uuid']:n['path'] for n in notes}
    for row in erratum['previous_40_candidates']:
        target = normalized(markdown_body(read_stable(ROOT/row['path']).decode()))
        for uuid in row['corrected_candidates']:
            source = normalized(markdown_body(read_stable(ROOT/by_uuid[uuid]).decode()))
            if target != source:
                raise ValueError('prior-40 comparison cannot be reproduced')
    return len(report['files']), len(erratum['previous_40_candidates'])


def verify_variants():
    report = read_json('_meta/WORKING-VARIANT-DELTA-2026-10-13.json')
    for row in report['files']:
        target = verified_file(row['path'],row['target_fingerprint'])
        if 'candidate' not in row:
            continue
        source = verified_file(row['candidate']['indexed_path'],row['candidate_snapshot_fingerprint'])
        a, b = word_tokens(target), word_tokens(source)
        current = [{'operation':op,'source_tokens':b[i:j],'working_tokens':a[k:l]}
                   for op,i,j,k,l in difflib.SequenceMatcher(None,b,a,autojunk=False).get_opcodes() if op!='equal']
        if current != row['operations']:
            raise ValueError('working-variant comparison cannot be reproduced')
    return len(report['files'])


def verify_audio():
    receipt = read_json('_meta/AUDIO-RESIDUAL-2026-10-13.json')
    source = ROOT/'assets/New Audio Note.mov'
    if fingerprint(read_stable(source)) != receipt['source_fingerprint']:
        raise ValueError('audio source altered')
    note = ROOT/'assets/New Audio Note — transcription.md'
    if fingerprint(read_stable(note)) != receipt['transcription_note_fingerprint']:
        raise ValueError('historical transcription note altered')
    pcm = subprocess.run(['ffmpeg','-nostdin','-v','error','-i',str(source),'-f','f32le','-acodec','pcm_f32le','pipe:1'],capture_output=True,check=True).stdout
    if pcm_statistics(pcm)['nonzero_samples'] or fingerprint(pcm) != receipt['decoders'][0]['pcm_fingerprint']:
        raise ValueError('audio silence proof cannot be reproduced')
    return pcm_statistics(pcm)['scalar_samples']


if __name__ == '__main__':
    try:
        lineage, prior = verify_lineage()
        variants = verify_variants()
        samples = verify_audio()
        print(json.dumps({'lineage_files_verified':lineage,'prior_candidates_verified':prior,
                          'working_variants_verified':variants,'silent_audio_scalar_samples':samples,
                          'historical_authorship_certified':False,'creative_capital_completeness_certified':False}))
    except (OSError,ValueError,KeyError,subprocess.CalledProcessError) as e:
        print('Residual evidence verification failed: '+str(e),file=sys.stderr)
        sys.exit(1)
