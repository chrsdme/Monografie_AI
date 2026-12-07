#!/usr/bin/env python3
"""Validate and assemble the English Studio translation without changing RO."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys

BOOK = Path('content/book')
MASTER = 'Monografie_AI_De_la_Chat_la_Sisteme_Agentice.md'
ID = re.compile(r'BOOK-[0-9]{4,}\Z')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def checked_path(folder, relative):
    if not isinstance(relative, str) or Path(relative).is_absolute():
        raise ValueError(f'Invalid relative path: {relative!r}')
    path = (folder / relative).resolve()
    if not path.is_relative_to(folder.resolve()):
        raise ValueError(f'Path escapes book directory: {relative}')
    return path


def citations(text):
    return Counter(sid for group in re.findall(r'\[(S[0-9]+(?:, S[0-9]+)*)\]', text)
                   for sid in group.split(', '))


def heading(text):
    return re.match(r'^(#{1,6}) (.+)


def structural_errors(ro, en, level):
    problems = []
    if level:
        rh, eh = heading(ro), heading(en)
        if not rh or not eh or len(rh[1]) != level or len(eh[1]) != level:
            problems.append('heading level mismatch')
        else:
            number = re.match(r'^(\d+(?:\.\d+)*\.) ', rh[2])
            if number and not eh[2].startswith(number[1] + ' '):
                problems.append('heading number mismatch')
    if citations(ro) != citations(en):
        problems.append('citation ID mismatch')
    if len(re.findall(r'^\s*```', ro, re.M)) != len(re.findall(r'^\s*```', en, re.M)):
        problems.append('code fence count mismatch')
    return problems


def inspect(repo):
    book = repo / BOOK
    en_root = book / 'en'
    manifest = json.loads((book / 'manifest.json').read_text(encoding='utf-8'))
    registry = json.loads((en_root / 'manifest.json').read_text(encoding='utf-8'))
    if manifest.get('schema_version') != 1 or manifest.get('source') != MASTER:
        raise ValueError('Unexpected Romanian manifest schema or source')
    if registry.get('schema_version') != 1 or registry.get('language') != 'en' or registry.get('source_language') != 'ro' or registry.get('source_manifest') != 'content/book/manifest.json':
        raise ValueError('Unexpected English registry schema')
    records = registry['translations']
    if not isinstance(records, dict):
        raise ValueError('Translations must be a mapping')
    source = {}
    for item in manifest['fragments']:
        sid = item['id']
        if not ID.fullmatch(sid) or sid in source:
            raise ValueError(f'Invalid or duplicate source ID: {sid}')
        data = checked_path(book, item['path']).read_bytes()
        source[sid] = (item, data)
    ro_bytes = b''.join(data for _, data in source.values())
    if digest(ro_bytes) != manifest['last_generated_sha256'] or ro_bytes != (repo / MASTER).read_bytes():
        raise ValueError('Romanian master and canonical fragments disagree')
    errors = [f'{sid}: unknown source ID' for sid in sorted(set(records) - set(source))]
    missing, draft, reviewed, valid = [], [], [], {}
    for sid, (item, ro_data) in source.items():
        if sid not in records:
            missing.append(sid)
            continue
        record = records[sid]
        if record.get('path') != f'fragments/{sid}.md' or record.get('status') not in ('draft', 'reviewed'):
            errors.append(f'{sid}: invalid path or status')
            continue
        path = checked_path(en_root, record['path'])
        if not path.is_file():
            errors.append(f'{sid}: registered translation file missing')
            continue
        data = path.read_bytes()
        problems = []
        if digest(ro_data) != record.get('source_sha256'):
            problems.append('Romanian source changed; retranslate or review the diff')
        if digest(data) != record.get('translation_sha256'):
            problems.append('English file changed; update registry only after review')
        if not data.strip():
            problems.append('empty translation')
        problems += structural_errors(ro_data.decode('utf-8'), data.decode('utf-8'), item['heading_level'])
        if problems:
            errors.extend(f'{sid}: {message}' for message in problems)
            continue
        valid[sid] = data
        (reviewed if record['status'] == 'reviewed' else draft).append(sid)
    return {'total': len(source), 'draft': draft, 'reviewed': reviewed,
            'missing': missing, 'errors': errors}, valid


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=Path('.'))
    parser.add_argument('command', choices=('status', 'check', 'assemble'))
    parser.add_argument('--allow-draft', action='store_true', help='Permit complete draft previews, never publication')
    parser.add_argument('--output', type=Path, help='Preview output relative to .studio-local')
    args = parser.parse_args(argv)
    try:
        report, valid = inspect(args.repo.resolve())
        print(json.dumps(report, indent=2))
        if report['errors']:
            return 1
        if args.command == 'status':
            return 0
        if report['missing'] or (report['draft'] and not args.allow_draft):
            print('Incomplete or unreviewed English edition; refusing assembly.', file=sys.stderr)
            return 1
        if args.command == 'assemble':
            if args.output is None or args.output.suffix != '.md':
                raise ValueError('Specify a Markdown --output relative to .studio-local')
            out = checked_path(args.repo / '.studio-local', str(args.output))
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(b''.join(valid.values()))
            print(f'Assembled preview: {out}')
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'BILINGUAL ERROR: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
, text.lstrip('\n'), re.M)


def structural_errors(ro, en, level):
    problems = []
    if level:
        rh, eh = heading(ro), heading(en)
        if not rh or not eh or len(rh[1]) != level or len(eh[1]) != level:
            problems.append('heading level mismatch')
        else:
            number = re.match(r'^(\d+(?:\.\d+)*\.) ', rh[2])
            if number and not eh[2].startswith(number[1] + ' '):
                problems.append('heading number mismatch')
    if citations(ro) != citations(en):
        problems.append('citation ID mismatch')
    if len(re.findall(r'^\s*```', ro, re.M)) != len(re.findall(r'^\s*```', en, re.M)):
        problems.append('code fence count mismatch')
    return problems


def inspect(repo):
    book = repo / BOOK
    en_root = book / 'en'
    manifest = json.loads((book / 'manifest.json').read_text(encoding='utf-8'))
    registry = json.loads((en_root / 'manifest.json').read_text(encoding='utf-8'))
    if manifest.get('schema_version') != 1 or manifest.get('source') != MASTER:
        raise ValueError('Unexpected Romanian manifest schema or source')
    if registry.get('schema_version') != 1 or registry.get('language') != 'en' or registry.get('source_language') != 'ro' or registry.get('source_manifest') != 'content/book/manifest.json':
        raise ValueError('Unexpected English registry schema')
    records = registry['translations']
    if not isinstance(records, dict):
        raise ValueError('Translations must be a mapping')
    source = {}
    for item in manifest['fragments']:
        sid = item['id']
        if not ID.fullmatch(sid) or sid in source:
            raise ValueError(f'Invalid or duplicate source ID: {sid}')
        data = checked_path(book, item['path']).read_bytes()
        source[sid] = (item, data)
    ro_bytes = b''.join(data for _, data in source.values())
    if digest(ro_bytes) != manifest['last_generated_sha256'] or ro_bytes != (repo / MASTER).read_bytes():
        raise ValueError('Romanian master and canonical fragments disagree')
    errors = [f'{sid}: unknown source ID' for sid in sorted(set(records) - set(source))]
    missing, draft, reviewed, valid = [], [], [], {}
    for sid, (item, ro_data) in source.items():
        if sid not in records:
            missing.append(sid)
            continue
        record = records[sid]
        if record.get('path') != f'fragments/{sid}.md' or record.get('status') not in ('draft', 'reviewed'):
            errors.append(f'{sid}: invalid path or status')
            continue
        path = checked_path(en_root, record['path'])
        if not path.is_file():
            errors.append(f'{sid}: registered translation file missing')
            continue
        data = path.read_bytes()
        problems = []
        if digest(ro_data) != record.get('source_sha256'):
            problems.append('Romanian source changed; retranslate or review the diff')
        if digest(data) != record.get('translation_sha256'):
            problems.append('English file changed; update registry only after review')
        if not data.strip():
            problems.append('empty translation')
        problems += structural_errors(ro_data.decode('utf-8'), data.decode('utf-8'), item['heading_level'])
        if problems:
            errors.extend(f'{sid}: {message}' for message in problems)
            continue
        valid[sid] = data
        (reviewed if record['status'] == 'reviewed' else draft).append(sid)
    return {'total': len(source), 'draft': draft, 'reviewed': reviewed,
            'missing': missing, 'errors': errors}, valid


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=Path('.'))
    parser.add_argument('command', choices=('status', 'check', 'assemble'))
    parser.add_argument('--allow-draft', action='store_true', help='Permit complete draft previews, never publication')
    parser.add_argument('--output', type=Path, help='Preview output relative to .studio-local')
    args = parser.parse_args(argv)
    try:
        report, valid = inspect(args.repo.resolve())
        print(json.dumps(report, indent=2))
        if report['errors']:
            return 1
        if args.command == 'status':
            return 0
        if report['missing'] or (report['draft'] and not args.allow_draft):
            print('Incomplete or unreviewed English edition; refusing assembly.', file=sys.stderr)
            return 1
        if args.command == 'assemble':
            if args.output is None or args.output.suffix != '.md':
                raise ValueError('Specify a Markdown --output relative to .studio-local')
            out = checked_path(args.repo / '.studio-local', str(args.output))
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(b''.join(valid.values()))
            print(f'Assembled preview: {out}')
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'BILINGUAL ERROR: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
