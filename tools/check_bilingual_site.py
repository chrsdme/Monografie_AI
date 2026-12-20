"""Validate actual bilingual HTML and exercise language switching in Chromium."""
import argparse
import functools
import json
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import threading
import xml.etree.ElementTree as ET

from playwright.sync_api import sync_playwright

ROOT = "https://chrsdme.github.io/Monografie_AI/"
RO_PDF = "Monografie_AI_De_la_Chat_la_Sisteme_Agentice.pdf"
EN_PDF = "Monograph_AI_From_Chat_to_Agentic_Systems_EN.pdf"


def audit_metadata(site, edition):
    from html.parser import HTMLParser
    class Page(HTMLParser):
        def __init__(self):
            super().__init__()
            self.language = None
            self.canonical = []
            self.alternates = {}
            self.ids = set()
            self.duplicate_ids = set()
            self.selectors = []
        def handle_starttag(self, tag, attrs):
            a = dict(attrs)
            if tag == "html":
                self.language = a.get("lang")
            if tag == "link" and a.get("rel") == "canonical":
                self.canonical.append(a.get("href"))
            if tag == "link" and a.get("rel") == "alternate":
                self.alternates[a.get("hreflang")] = a.get("href")
            if a.get("id"):
                if a["id"] in self.ids:
                    self.duplicate_ids.add(a["id"])
                self.ids.add(a["id"])
            if tag == "a" and "locale-link" in a.get("class", "").split():
                self.selectors.append(a.get("hreflang"))
    def pages(folder, exclude_ro=False):
        return {p.relative_to(folder).as_posix(): p for p in folder.rglob("index.html")
                if not (exclude_ro and (p.relative_to(folder).parts[0] == "ro" or p.relative_to(folder).as_posix() == "en/index.html"))}
    en, ro = pages(site, True), pages(site/"ro")
    assert en and en.keys() == ro.keys(), "Missing equivalent HTML pages"
    for path in sorted(en):
        route = path.removesuffix("index.html")
        alternate = {"en": ROOT+route, "ro": ROOT+"ro/"+route, "x-default": ROOT+route}
        for lang, p in (("en", en[path]), ("ro", ro[path])):
            doc = Page()
            doc.feed(p.read_text(encoding="utf-8"))
            assert not doc.duplicate_ids, (path, lang, sorted(doc.duplicate_ids))
            if path == "anexe/bibliografie/index.html":
                source_ids = {i for i in doc.ids if i.startswith("s") and i[1:].isdigit()}
                assert source_ids, (lang, "Missing bibliography IDs")
                if lang == "en":
                    en_bib_ids = source_ids
                else:
                    assert source_ids == en_bib_ids, "Bibliography ID parity"
            assert doc.language == lang, (path, lang, doc.language)
            assert doc.canonical == [alternate[lang]], (path, doc.canonical)
            assert all(doc.alternates.get(k) == v for k,v in alternate.items()), (path, doc.alternates)
            assert sorted(doc.selectors) == ["en", "ro"], (path, doc.selectors)
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls = [e.text for e in ET.parse(site/"sitemap.xml").findall(".//s:loc", ns)]
    expected = {ROOT + prefix + p.removesuffix("index.html") for p in en for prefix in ("", "ro/")}
    assert set(urls) == expected and len(urls) == len(expected), "Sitemap parity"
    for lang, folder in (("en", site), ("ro", site/"ro")):
        search = json.loads((folder/"search/search_index.json").read_text(encoding="utf-8"))
        value = search["config"]["lang"]
        assert lang in ([value] if isinstance(value, str) else value), (lang, value)
        assert search["docs"], "Empty search index"
        assert edition in (folder/"index.html").read_text(encoding="utf-8"), "Edition missing from homepage"
    assert (site/"downloads"/RO_PDF).read_bytes() == (site/"ro/downloads"/RO_PDF).read_bytes(), "Legacy RO download differs"
    assert (site/"downloads"/EN_PDF).is_file()
    print(f"PASS: {len(en)} paired pages, canonical/hreflang, two search indexes, {len(urls)} sitemap URLs")


def audit_browser(site, screenshots):
    # Serve with the same project prefix used by Pages.
    parent = site.parent/"browser-server"
    parent.mkdir(exist_ok=True)
    mount = parent/"Monografie_AI"
    if not mount.exists():
        mount.symlink_to(site.resolve(), target_is_directory=True)
    class Quiet(SimpleHTTPRequestHandler):
        def log_message(self, *_):
            pass
    server = ThreadingHTTPServer(("127.0.0.1", 0),
                                functools.partial(Quiet, directory=str(parent)))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    root = f"http://127.0.0.1:{server.server_port}/Monografie_AI/"
    screenshots.mkdir(parents=True, exist_ok=True)
    anchor = "217-studiul-de-caz-e-acelasi-retur-prin-trei-arhitecturi"
    route = "partea-5/21-studii-de-caz/"
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(headless=True)
            # Preserve historical section anchors after editorial heading changes.
            compatibility = browser.new_page()
            for prefix in ("", "ro/"):
                for compat_route, old_id in (("partea-5/21-studii-de-caz/", "216-cum-citim-un-caz-cu-cifre-raleigh-si-cordoba"), ("partea-5/22-cum-incepi/", "227-un-plan-de-invatare-aplicabila")):
                    compatibility.goto(root + prefix + compat_route + "#" + old_id, wait_until="domcontentloaded")
                    assert compatibility.locator(f'[id="{old_id}"]').count() == 1, (prefix, old_id)
            compatibility.close()
            # Both the new English primary anchor and old RO alias must resolve.
            redirect_page = browser.new_page()
            redirect_page.goto(root + "en/", wait_until="domcontentloaded")
            redirect_page.wait_for_url(root)
            assert redirect_page.locator("html").get_attribute("lang") == "en"
            redirect_page.close()
            anchor_page = browser.new_page()
            a2a_route = "partea-3/14-orchestrare/"
            english_anchor = "145-coordination-patterns"
            romanian_anchor = "145-modele-de-coordonare"
            anchor_page.goto(root + a2a_route + "#" + english_anchor, wait_until="domcontentloaded")
            assert anchor_page.locator(f'h2[id="{english_anchor}"],h3[id="{english_anchor}"]').count() == 1
            assert anchor_page.locator(f'[id="{romanian_anchor}"]').count() == 1
            assert anchor_page.locator(f'a[href="#{english_anchor}"]').count() >= 1
            anchor_page.locator('.locale-link[hreflang="ro"]').click()
            anchor_page.wait_for_url(root + "ro/" + a2a_route + "#" + romanian_anchor)
            assert anchor_page.locator(f'[id="{romanian_anchor}"]').count() == 1
            anchor_page.locator('.locale-link[hreflang="en"]').click()
            anchor_page.wait_for_url(root + a2a_route + "#" + romanian_anchor)
            assert anchor_page.locator(f'[id="{romanian_anchor}"]').count() == 1
            anchor_page.close()
            for width in (360, 390, 1440):
                page = browser.new_page(viewport={"width": width, "height": 900})
                page.goto(root + route + "#" + anchor, wait_until="domcontentloaded")
                assert page.locator(f'[id="{anchor}"]').count() == 1
                assert page.locator(".md-header > .locale-switch").count() == 1, "Selector must be a direct header child"
                for lang in ("ro", "en"):
                    link = page.locator(f'.locale-link[hreflang="{lang}"]')
                    assert link.is_visible(), (width, lang)
                    box = link.bounding_box()
                    if not box or box["x"] < 0 or box["x"] + box["width"] > width + 1:
                        page.screenshot(path=str(screenshots/f"failed-{lang}-{width}.png"))
                        diagnostic = page.evaluate("""() => ({
                          scrollX:scrollX, innerWidth:innerWidth,
                          scrollWidth:document.documentElement.scrollWidth,
                          header:document.querySelector('.md-header').getBoundingClientRect().toJSON(),
                          selector:document.querySelector('.locale-switch').getBoundingClientRect().toJSON()
                        })""")
                        raise AssertionError((width, lang, box, diagnostic))
                    link.focus()
                    assert link.evaluate("(e) => e === document.activeElement"), "Keyboard focus failed"
                    link.press("Enter")
                    page.wait_for_url(root + ("ro/" if lang=="ro" else "") + route + "#" + anchor)
                    assert page.locator("html").get_attribute("lang") == lang
                    assert page.locator(f'[id="{anchor}"]').count() == 1
                    assert page.locator(f'.locale-link[hreflang="{lang}"][aria-current=page]').count() == 1
                    for scheme in ("slate", "default"):
                        page.evaluate("(s) => document.body.setAttribute('data-md-color-scheme', s)", scheme)
                        assert page.locator(".locale-switch").is_visible()
                        page.screenshot(path=str(screenshots/f"{lang}-{width}-{scheme}-chapter.png"))
                for lang in ("en", "ro"):
                    page.goto(root+("ro/" if lang=="ro" else ""), wait_until="domcontentloaded")
                    assert page.locator(".tech-hero").count() == 1
                    assert page.locator(".tech-hero .tech-button-primary").get_attribute("href") == "introducere/"
                    pdf = ("Monograph_AI_From_Chat_to_Agentic_Systems_EN.pdf" if lang == "en"
                           else "Monografie_AI_De_la_Chat_la_Sisteme_Agentice.pdf")
                    assert page.locator(".tech-hero .tech-button-outline").get_attribute("href") == "downloads/" + pdf
                    assert page.locator(".tech-path a").count() == 5
                    assert page.evaluate("document.documentElement.scrollWidth") <= width + 1, (
                        f"Homepage overflows at {width}px in {lang}"
                    )
                    for scheme in ("slate", "default"):
                        page.evaluate("(s) => document.body.setAttribute('data-md-color-scheme', s)", scheme)
                        assert page.locator(".locale-switch").is_visible()
                        page.screenshot(path=str(screenshots/f"{lang}-{width}-{scheme}-home.png"))
                page.close()
            browser.close()
        print("PASS: EN/RO section-preserving keyboard navigation at 360, 390, 1440 px; dark/light screenshots")
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--site", type=Path, required=True)
    p.add_argument("--edition", required=True)
    args = p.parse_args()
    audit_metadata(args.site, args.edition)
    audit_browser(args.site, args.site.parent/"screenshots")


if __name__ == "__main__":
    main()
