#!/usr/bin/env python3
"""Build isolated bilingual previews; never deploy or modify canonical sources."""
import argparse
import json
import posixpath
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit

import yaml
import xml.etree.ElementTree as ET
import archive_en
from markdown.extensions.toc import slugify
import bilingual
import build
from check_site_links import audit

ROOT_URL = "https://chrsdme.github.io/Monografie_AI/"
EN_PDF = "Monograph_AI_From_Chat_to_Agentic_Systems_EN.pdf"
RO_PDF = build.DEFAULT_MD.removesuffix(".md") + ".pdf"
PARTS = dict(zip(("I", "II", "III", "IV", "V"), range(1, 6)))
SUPPLEMENTARY = ("index.md", "contribuie.md", "despre.md",
    "articole/elephant-goldfish-model.md", "colectii/index.md",
    "colectii/resurse.md", "colectii/orchestrare-multi-agent.md",
    "colectii/experimente.md", "colectii/fb-ai-romania.md")


def headings(text):
    """Find Markdown headings, ignoring fenced examples."""
    fenced = False
    result = []
    for i, line in enumerate(text.splitlines()):
        if line.lstrip().startswith("\x60\x60\x60"):
            fenced = not fenced
        elif not fenced:
            m = re.match(r"^(#{1,6}) (.+)$", line)
            if m:
                result.append((i, len(m[1]), m[2]))
    return result


def anchor(title):
    return slugify(re.sub(r"[\x60*_]", "", title), "-")


def paired_headings(ro, en):
    """Keep historical section IDs identical in both languages."""
    rh, eh = headings(ro), headings(en)
    if len(rh) != len(eh) or [x[1] for x in rh] != [x[1] for x in eh]:
        raise ValueError("RO/EN heading structure differs: " + ro[:100])
    lines = en.splitlines(keepends=True)
    for (_, _, r), (i, _, _) in zip(rh, eh):
        tag = anchor(r)
        if not tag:
            raise ValueError("Empty compatibility anchor")
        # Attr-list syntax for MkDocs; Pandoc uses the same explicit ID.
        lines[i] = lines[i].rstrip("\n") + " {#" + tag + "}\n"
    return "".join(lines)


def route_fragment(item, ro, current):
    h = bilingual.heading(ro)
    if not h:
        return current
    title = h[2]
    if item["id"] in ("BOOK-0002", "BOOK-0005"):
        return None
    if item["id"] in ("BOOK-0003", "BOOK-0004"):
        return "introducere.md"
    if item["heading_level"] == 1:
        m = re.match(r"Partea ([IVX]+)\.", title)
        if m:
            return build.PART_DIRS[PARTS[m[1]]] + "/index.md"
        m = re.match(r"Anexa ([A-E])\.", title)
        if m:
            return build.ANNEX_FILES[m[1]]
        if title.startswith("Bibliografie"):
            return build.BIB_FILE
    if item["heading_level"] == 2:
        m = re.match(r"(\d+)\. ", title)
        if m:
            return build.CHAP_FILES[int(m[1])]
    return current


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def local_links(text, rel, known):
    """Rewrite the book's historical absolute wiki deep links to local Markdown."""
    def replace(match):
        uri = match[1]
        parts = urlsplit(uri)
        path = parts.path.removeprefix("/Monografie_AI/")
        path = path.removeprefix("ro/").rstrip("/")
        candidates = (path + ".md", path + "/index.md") if path else ("index.md",)
        target = next((p for p in candidates if p in known), None)
        if target is None:
            return match[0]
        relative = posixpath.relpath(target, posixpath.dirname(rel) or ".")
        return "](" + relative + ("#" + parts.fragment if parts.fragment else "") + ")"
    return re.sub(r"\]\((" + re.escape(ROOT_URL) + r"[^)\s]+)\)", replace, text)


def build_english_sources(repo, en_dir, records, publish=False):
    book = repo / bilingual.BOOK
    manifest = json.loads((book / "manifest.json").read_text(encoding="utf-8"))
    pages, current = {}, None
    pdf_chunks, toc_lines = [], []
    titles = {}
    for item in manifest["fragments"]:
        sid = item["id"]
        ro = (book / item["path"]).read_text(encoding="utf-8")
        en = records[sid].decode("utf-8")
        # Generated TOC uses actual translated headings, not hand-written labels.
        if sid == "BOOK-0005":
            pdf_chunks.append(None)
            current = None
            continue
        tagged = paired_headings(ro, en)
        # Remove manually embedded historic bibliography anchors: the existing
        # bibliography renderer adds one anchor per source ID.
        if sid == "BOOK-0241":
            tagged = re.sub(r'^<a id="s\d+"></a>\n+', "", tagged, flags=re.M)
        pdf_chunks.append(tagged)
        current = route_fragment(item, ro, current)
        if current is None:
            continue
        if item["heading_level"] and current not in titles:
            titles[current] = bilingual.heading(en)[2]
        pages.setdefault(current, []).append(tagged)
        if (item["heading_level"] == 1 or
            item["heading_level"] == 2 and re.match(r"^\d+\. ", bilingual.heading(ro)[2]) or
            sid in ("BOOK-0003", "BOOK-0004")):
            rh = bilingual.heading(ro)[2]
            eh = bilingual.heading(en)[2]
            indent = "  " if re.match(r"^\d+\. ", rh) else ""
            toc_lines.append(f"{indent}- [{eh}](#{anchor(rh)})")
        elif item["heading_level"] == 3:
            rh = bilingual.heading(ro)[2]
            if build.is_lab_toc_section(rh):
                eh = bilingual.heading(en)[2]
                toc_lines.append(f"    - [{eh}](#{anchor(rh)})")
    pdf = "".join(
        x if x is not None else "## Table of contents\n\n<!-- TOC:START -->\n" +
        "\n".join(toc_lines) + "\n<!-- TOC:END -->\n\n" for x in pdf_chunks
    )
    known = set(pages) | set(SUPPLEMENTARY)
    for rel, chunks in pages.items():
        text = "".join(chunks)
        if rel == "introducere.md":
            text = "# Introduction {#introducere}\n\n" + text
        elif rel in build.CHAP_FILES.values():
            text = "\n".join(build.demote_headings(text.splitlines(), -1))
        elif rel == build.BIB_FILE:
            text = build.add_bib_anchors(text)
        elif re.fullmatch(r"partea-\d/index.md", rel):
            part = rel.split("/")[0]
            text += "\n## Chapters in this part {#capitolele-acestei-parti}\n\n" + "\n".join(
                f"- [{titles[p]}]({p.split('/', 1)[1]})"
                for p in build.CHAP_FILES.values() if p.startswith(part + "/")
            )
        up = "../" * rel.count("/")
        text = build.link_citations(text, up + build.BIB_FILE)
        text = build.fix_images(text, up + build.WIKI_FIG_DIR + "/")
        write(en_dir / rel, local_links(text, rel, known))
    for rel in SUPPLEMENTARY:
        ro = (repo / "wiki" / rel).read_text(encoding="utf-8")
        en = (repo / "content/wiki/en" / rel).read_text(encoding="utf-8")
        if rel != "index.md":
            en = paired_headings(ro, en)
        if rel == "articole/elephant-goldfish-model.md":
            en = build.link_citations(en, "../" + build.BIB_FILE)
        write(en_dir / rel, local_links(en, rel, known))
        titles[rel] = bilingual.heading(en)[2].split(" {#", 1)[0] if bilingual.heading(en) else "Home"
    # Keep the existing Tech home layout and generate its edition panel.
    fm = dict(re.findall(r'^(\w+): "?([^"\n]+)"?$', pdf.split("---", 2)[1], re.M))
    home = en_dir / "index.md"
    block = build.index_block(fm)
    for ro, en in (
        ("Editia curenta", "Current edition"), ("EDITIA CURENTA", "CURRENT EDITION"),
        ("Editia ", "Edition "), ("Autor:", "Author:"), ("Licenta:", "Licence:"),
        ("Ce s-a schimbat fata de editia", "Changes since edition"),
        ("Descarca PDF-ul curent", "Download current PDF" if publish else "Download draft PDF"),
        ("Arhiva editiilor PDF", "PDF edition archive"), ("Sursa pe GitHub", "Source on GitHub"),
        (RO_PDF, EN_PDF),
        (fm["changelog_anchor"], build.read_master(repo / build.DEFAULT_MD)[1]["changelog_anchor"]),
    ):
        block = block.replace(ro, en)
    write(home, re.sub(r"<!-- MONOGRAFIE:START -->.*?<!-- MONOGRAFIE:END -->",
        lambda _: block, home.read_text(encoding="utf-8"), flags=re.S))
    titles["introducere.md"] = "Introduction"
    titles[build.ANNEX_FILES["D"]] = "Method, sources and edition history"
    return pdf, titles


def configure(repo, work, lang, docs, site, titles, publish=False):
    config = yaml.safe_load((repo / "mkdocs.yml").read_text(encoding="utf-8"))
    config.update(docs_dir=str(docs), site_dir=str(site),
        site_url=ROOT_URL + ("ro/" if lang == "ro" else ""))
    config["theme"]["language"] = lang
    # Prevent cached header state from retaining a previous page's language link.
    config["theme"]["features"] = [x for x in config["theme"]["features"] if x != "navigation.instant"]
    config["plugins"] = [{"search": {"lang": lang}}]
    config["hooks"] = [str(repo / "tools/bilingual_hook.py")]
    config.setdefault("extra", {}).update(preview_locale=lang, publication_mode=publish)
    if lang == "en":
        config["site_name"] = "From AI conversation to verifiable agentic systems"
        config["site_description"] = "Educational documentation about AI models, context, RAG, harnesses, agents, orchestration and evaluation."
        for palette, name in zip(config["theme"]["palette"], ("Switch to light mode", "Switch to dark Tech mode")):
            palette["toggle"]["name"] = name
        groups = {"Partea I": "Part I", "Partea II": "Part II", "Partea III": "Part III",
            "Partea IV": "Part IV", "Partea V": "Part V", "Articole": "Articles",
            "Anexe": "Appendices", "Colectii si comunitate": "Collections and community"}
        def translate_nav(nodes):
            out = []
            for node in nodes:
                for label, value in node.items():
                    out.append({groups[label]: translate_nav(value)} if isinstance(value, list)
                               else {titles[value]: value})
            return out
        config["nav"] = translate_nav(config["nav"])
    path = work / (lang + ".yml")
    write(path, yaml.safe_dump(config, allow_unicode=True, sort_keys=False))
    subprocess.run([sys.executable, "-m", "mkdocs", "build", "--strict", "-f", str(path)], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument("--publish", action="store_true", help="Build production layout, never deploy directly")
    parser.add_argument("--archive", action="store_true", help="Persist the English PDF in the main release job")
    parser.add_argument("--ro-pdf", type=Path, help="Use the verified archived Romanian PDF")
    args = parser.parse_args()
    if args.archive and (not args.publish or not args.ro_pdf):
        parser.error("--archive requires --publish and --ro-pdf")
    repo = args.repo.resolve()
    report, records = bilingual.inspect(repo, release_overlay=True)
    if report["errors"] or report["missing"]:
        raise ValueError("Translation incomplete: " + json.dumps(report))
    work = repo / ".studio-local/bilingual-preview"
    if work.exists():
        if work.is_symlink():
            raise ValueError("Preview path is a symlink")
        shutil.rmtree(work)
    work.mkdir(parents=True)
    ro_stage, en_stage = work / "ro-source", work / "en-source"
    ro_stage.mkdir()
    en_stage.mkdir()
    ro_docs, en_docs = ro_stage / "wiki", en_stage / "wiki"
    shutil.copytree(repo / "wiki", ro_docs)
    shutil.copytree(repo / build.FIG_SRC_DIR, ro_stage / build.FIG_SRC_DIR)
    shutil.copytree(repo / "Monografie_AI_figuri_en", en_stage / build.FIG_SRC_DIR)
    shutil.copytree(repo / "Monografie_AI_figuri_en", en_docs / build.WIKI_FIG_DIR)
    shutil.copytree(repo / "wiki/stylesheets", en_docs / "stylesheets")
    ro_md = ro_stage / build.DEFAULT_MD
    shutil.copyfile(repo / build.DEFAULT_MD, ro_md)
    build.build_wiki(ro_stage, ro_md, {})
    en_text, titles = build_english_sources(repo, en_docs, records, args.publish)
    en_md = en_stage / EN_PDF.replace(".pdf", ".md")
    # Explicit Romanian compatibility IDs make the original internal links
    # resolvable within the English PDF, without an external browser.
    notice = ("**Translation status:** structurally validated English translation; independent editorial review is pending."
              if report["draft"] else "**Translation status:** reviewed English translation.")
    en_text = re.sub(r"(?m)^(## Editorial note[^\n]*\n)", lambda m: m[1] + "\n" + notice + "\n", en_text, count=1)
    en_text = en_text.replace("lang: en\n", 'lang: en\ntranslation_status: "' +
                              ("provisional" if report["draft"] else "reviewed") + '"\n', 1)
    write(en_md, en_text if args.publish else en_text.replace("lang: en\n", 'lang: en\npreview: "true"\n', 1))
    for stage, md, name in ((ro_stage, ro_md, RO_PDF), (en_stage, en_md, EN_PDF)):
        pdf = stage / name
        if stage == ro_stage and args.ro_pdf:
            metadata = json.loads((repo / "docs/.publication.json").read_text(encoding="utf-8"))
            data = args.ro_pdf.resolve().read_bytes()
            if archive_en.digest(data) != metadata["pdf_sha256"] or metadata["edition"] != build.read_master(md)[1]["edition"]:
                raise ValueError("RO archive does not match the current release")
            pdf.write_bytes(data)
        else:
            result = build.build_pdf(stage, md, pdf)
            if result["fara_pagina"] or not result["numere_stabile"]:
                raise ValueError("Unstable PDF table of contents: " + str(result))
        fm = build.read_master(md)[1]
        archive_en.verify_pdf(pdf, fm["title"], fm["edition"], stage == en_stage)
        if stage == en_stage and args.archive:
            archive_en.archive(repo, pdf, fm["edition"], archive_en.fingerprint(md, stage / build.FIG_SRC_DIR))
            archive_en.verify_pdf(pdf, fm["title"], fm["edition"], True)
        download = stage / "wiki/downloads"
        download.mkdir(exist_ok=True)
        shutil.copyfile(pdf, download / name)
    # Convert historical absolute RO article/chapter URLs to same-locale links.
    ro_known = {p.relative_to(ro_docs).as_posix() for p in ro_docs.rglob("*.md")}
    for p in ro_docs.rglob("*.md"):
        text = local_links(p.read_text(encoding="utf-8"), p.relative_to(ro_docs).as_posix(), ro_known)
        if p.name == "contribuie.md":
            text = text.replace("Monografie_AI%2Fcontribuie%2F", "Monografie_AI%2Fro%2Fcontribuie%2F")
        write(p, text)
    # The legacy public PDF URL remains valid on the EN root.
    shutil.copyfile(ro_stage / RO_PDF, en_docs / "downloads" / RO_PDF)
    en_known = {p.relative_to(en_docs).as_posix() for p in en_docs.rglob("*.md")}
    if ro_known != en_known:
        raise ValueError(f"Page parity failed: RO-only={ro_known-en_known}; EN-only={en_known-ro_known}")
    site = work / "site"
    configure(repo, work, "en", en_docs, site, titles, args.publish)
    configure(repo, work, "ro", ro_docs, work / "ro-site", {}, args.publish)
    shutil.move(str(work / "ro-site"), str(site / "ro"))
    # Root sitemap indexes both locale builds. Keep /ro/sitemap.xml too.
    ns = "http://www.sitemaps.org/schemas/sitemap/0.9"
    root = ET.parse(site / "sitemap.xml")
    local = ET.parse(site / "ro/sitemap.xml")
    for url in local.getroot():
        root.getroot().append(url)
    ET.register_namespace("", ns)
    root.write(site / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    # MkDocs emits a gzipped sitemap as well.
    import gzip
    (site / "sitemap.xml.gz").write_bytes(gzip.compress((site / "sitemap.xml").read_bytes(), mtime=0))
    # Compatibility landing for shared English links; canonical EN stays at root.
    write(site / "en/index.html", """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="https://chrsdme.github.io/Monografie_AI/">
<meta http-equiv="refresh" content="0; url=../">
<title>English edition</title></head>
<body><p>The English edition is available at <a href="../">the main site</a>.</p>
<script>location.replace("../" + location.search + location.hash);</script>
</body></html>""")
    pages, checked, errors = audit(site)
    if errors:
        raise ValueError("Bilingual HTML link audit: " + json.dumps(errors[:50]))
    print(f"PASS: {len(en_known)} paired Markdown pages; {pages} HTML pages; {checked} local links")
    from check_bilingual_site import audit_metadata, audit_browser
    audit_metadata(site, build.read_master(ro_md)[1]["edition"])
    audit_browser(site, work / "screenshots")
    print("Production layout built; deployment is handled only by the Pages workflow." if args.publish
          else "DRAFT PREVIEW ONLY: no production deployment or archival performed.")


if __name__ == "__main__":
    main()
