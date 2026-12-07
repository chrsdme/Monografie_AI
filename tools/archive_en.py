"""Immutable English PDF archive; bind it to the actual paired edition and input."""
import hashlib
import json
import shutil
from pathlib import Path

from pypdf import PdfReader

STEM = "Monograph_AI_From_Chat_to_Agentic_Systems_EN"
META = ".publication-en.json"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fingerprint(md, figures):
    h = hashlib.sha256()
    h.update(md.read_bytes())
    for path in sorted(figures.glob("*.svg")):
        h.update(path.name.encode() + b"\0" + bytes.fromhex(digest(path.read_bytes())))
    return h.hexdigest()


def verify_pdf(path, title, edition, english=True):
    pdf = PdfReader(str(path))
    if len(pdf.pages) < 20 or path.stat().st_size < 50_000:
        raise ValueError("PDF incomplete")
    if pdf.metadata.title != title:
        raise ValueError("PDF metadata title does not match manuscript")
    def titles(items):
        for item in items:
            if isinstance(item, list):
                yield from titles(item)
            else:
                yield item.title
    headings = list(titles(pdf.outline))
    appendix = "Appendix" if english else "Anexa"
    required = [f"{n}. " for n in range(1, 23)] + [
        f"{appendix} {letter}." for letter in "ABCDE"] + [
        "Bibliography" if english else "Bibliografie"]
    missing = [key for key in required if not any(t.startswith(key) for t in headings)]
    if missing:
        raise ValueError("Missing PDF outline entries: " + repr(missing))
    cover = " ".join(pdf.pages[0].extract_text().split())
    if edition not in cover:
        raise ValueError("PDF cover edition differs")
    print(f"PDF {'EN' if english else 'RO'}: {len(pdf.pages)} pages; edition {edition}; full outline")


def archive(repo, rendered, version, source_hash):
    docs = repo / "docs"
    historical = docs / f"{STEM}_{version}.pdf"
    meta_path = docs / META
    if historical.exists():
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        expected = {"edition": version, "archived_pdf": historical.name,
                    "pdf_sha256": digest(historical.read_bytes()), "source_sha256": source_hash}
        if meta != expected:
            raise ValueError("Existing English edition differs in provenance; immutable archive refused")
        print(f"ARCHIVE EN: reusing immutable {historical.name}")
    else:
        if not rendered.is_file() or rendered.stat().st_size < 50_000:
            raise ValueError("English rendered PDF missing")
        # Exclusive creation prevents accidental replacement.
        with historical.open("xb") as out:
            out.write(rendered.read_bytes())
        expected = {"edition": version, "archived_pdf": historical.name,
                    "pdf_sha256": digest(historical.read_bytes()), "source_sha256": source_hash}
        meta_path.write_text(json.dumps(expected, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    shutil.copyfile(historical, docs / (STEM + ".pdf"))
    if rendered.resolve() != historical.resolve():
        shutil.copyfile(historical, rendered)
    # Preserve the historical Romanian archive block.
    readme = docs / "README.md"
    text = readme.read_text(encoding="utf-8")
    start, end = "<!-- ARCHIVE-EN:START -->", "<!-- ARCHIVE-EN:END -->"
    files = sorted(docs.glob(STEM + "_*.pdf"),
                   key=lambda p: tuple(map(int, p.stem.removeprefix(STEM + "_").split("."))), reverse=True)
    block = "\n".join([start, "## English PDF editions", "",
                       f"[Current English PDF]({STEM}.pdf), edition {version}.", "",
                       *[f"- [Edition {p.stem.removeprefix(STEM + '_')}]({p.name})" for p in files],
                       end])
    import re
    if start in text and end in text:
        text = re.sub(re.escape(start) + r".*?" + re.escape(end), lambda _: block, text, flags=re.S)
    else:
        text = text.rstrip() + "\n\n" + block + "\n"
    readme.write_text(text.rstrip() + "\n", encoding="utf-8")
    return historical
