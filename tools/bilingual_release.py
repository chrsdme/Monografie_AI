"""Project release-only RO metadata into EN without blessing stale translations."""
import hashlib
import re
import subprocess
from pathlib import Path

import release

MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December")
RO_PATTERNS = {
    "BOOK-0001": [r'^' + field + r': "[^"\n]+"$'
                  for field in ("edition", "previous_edition", "changelog_anchor", "date")],
    "BOOK-0002": [r'^\*Editia [^\n]* \| Autor: [^\n]*\*$'],
    "BOOK-0004": [r'^\*\*Ce este nou fata de editia [^\n]+$'],
    "BOOK-0232": [r'^- \*\*Editia curenta:\*\* [^\n]+$', r'^- \*\*Citare recomandata:\*\* [^\n]+$'],
    "BOOK-0242": [r'^\*Sfarsitul editiei [^\n]+$'],
}
CATEGORY = {
    "Continutul monografiei: modificari ale sursei Markdown canonice.": "Book content: changes to the canonical Markdown source.",
    "Documentatia web: pagini sau legaturi actualizate.": "Web documentation: updated pages or links.",
    "Ilustratii: modificari ale figurilor.": "Illustrations: updates to figures.",
    "Publicare si verificari: modificari ale instrumentelor si pipeline-ului.": "Publication and verification: changes to tools and pipeline.",
    "Materiale suplimentare: actualizari in directorul docs.": "Supplementary materials: updates in the docs directory.",
    "Actualizare a materialelor proiectului.": "Update to project materials.",
}
NOTE = "- **Nota:** aceasta lista este generata din fisierele modificate; detaliile editoriale se verifica in diff-ul commitului indicat."


def unique(text, pattern):
    matches = re.findall(pattern, text, re.M)
    if len(matches) != 1:
        raise ValueError("Expected one release marker: " + pattern)
    return matches[0]


def replace_one(text, pattern, value):
    unique(text, pattern)
    return re.sub(pattern, lambda _: value, text, count=1, flags=re.M)


def release_fields(master):
    fields = {name: release.field(master, name) for name in
              ("edition", "previous_edition", "date", "changelog_anchor", "author", "license", "wiki")}
    day, month, year = fields["date"].split()
    fields["date"] = f"{day} {MONTHS[release.MONTHS.index(month)]} {year}"
    fields["year"] = year
    match = re.fullmatch(r"e(\d+)-modificari-de-la-editia-[0-9]+-la-[0-9]+", fields["changelog_anchor"])
    if not match:
        raise ValueError("Unexpected release anchor")
    fields["n"] = match[1]
    return fields


def project_metadata(sid, old_ro, new_ro, en, f):
    """Only the exact anchored release fields may differ from the hashed baseline."""
    if sid not in RO_PATTERNS:
        raise ValueError("Not a generated release field")
    old, new = old_ro.decode(), new_ro.decode()
    for pattern in RO_PATTERNS[sid]:
        old = replace_one(old, pattern, unique(new, pattern))
    if old != new:
        raise ValueError("Non-release editorial text changed")
    e, p, d, n = f["edition"], f["previous_edition"], f["date"], f["n"]
    if sid == "BOOK-0001":
        for key in ("edition", "previous_edition", "changelog_anchor", "date"):
            en = replace_one(en, rf'^{key}: "[^"\n]+"$', f'{key}: "{f[key]}"')
    elif sid == "BOOK-0002":
        en = replace_one(en, r'^\*Edition [^\n]* \| Author: [^\n]*\*$',
            f'*Edition {e} | {d} | Author: {f["author"]} | Licence: {f["license"]}*')
    elif sid == "BOOK-0004":
        en = replace_one(en, r'^\*\*What is new compared with edition [^\n]+$',
            f'**What is new compared with edition {p}.** The changes are described in Appendix E.{n}; see E.{n} for the originating commit and areas affected.')
    elif sid == "BOOK-0232":
        en = replace_one(en, r'^- \*\*Current edition:\*\* [^\n]+$',
            f'- **Current edition:** {e}, {d} (previous edition: {p}).')
        title = unique(en, r'^- \*\*Title:\*\* (.+)\.$')
        en = replace_one(en, r'^- \*\*Recommended citation:\*\* [^\n]+$',
            f'- **Recommended citation:** {f["author"]} ({f["year"]}), *{title}*, edition {e}, {d}, {f["wiki"]}.')
    elif sid == "BOOK-0242":
        en = replace_one(en, r'^\*End of edition [0-9.]+\.', f'*End of edition {e}.')
    return en.encode()


def generated_history(item, data):
    if (item["title_at_migration"] != "Release changelog" or item["heading_level"] != 2
            or item["path"] != f'fragments/{item["id"]}-release-changelog.md'):
        raise ValueError("Not a generated release changelog")
    text = data.decode()
    lines = text.strip().splitlines()
    m = re.fullmatch(r"## E\.(\d+)\. Modificari de la editia ([0-9.]+) la ([0-9.]+)", lines[0])
    if not m or len(lines) < 5 or lines[1] or lines[-1] != NOTE:
        raise ValueError("Unrecognised release changelog structure")
    origin = re.fullmatch(r"- \*\*Origine:\*\* commitul (\x60[0-9a-f]{12}\x60); mesaj: (.+)", lines[2])
    if not origin or any(not line.startswith("- ") or line[2:] not in CATEGORY for line in lines[3:-1]):
        raise ValueError("Unknown release changelog content")
    out = [f"## E.{m[1]}. Changes from edition {m[2]} to {m[3]}", "",
           f"- **Origin:** commit {origin[1]}; message: {origin[2]}"]
    out += ["- " + CATEGORY[line[2:]] for line in lines[3:-1]]
    out += ["- **Note:** this list is generated from modified files; check the indicated commit diff for editorial details."]
    return (re.match(r'^\n*', text)[0] + "\n".join(out) + re.search(r'\n*$', text)[0]).encode()


def project(repo, registry, item, ro, en, record, fields):
    if record is None:
        return generated_history(item, ro)
    snapshot = registry["source_snapshot"]
    if not re.fullmatch(r"[0-9a-f]{40}", snapshot):
        raise ValueError("Invalid pinned translation snapshot")
    if item["id"] not in RO_PATTERNS:
        raise ValueError("Changed editorial fragment requires retranslation")
    old = subprocess.check_output(
        ["git", "show", f'{snapshot}:content/book/{item["path"]}'], cwd=repo)
    if hashlib.sha256(old).hexdigest() != record["source_sha256"]:
        raise ValueError("Pinned baseline does not match translation source hash")
    return project_metadata(item["id"], old, ro, en.decode(), fields)
