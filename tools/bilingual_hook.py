"""MkDocs preview hook: same-page language controls and locale metadata."""
import html
import posixpath
import re
from urllib.parse import urlencode
from markdown.extensions.toc import slugify

ROOT = "https://chrsdme.github.io/Monografie_AI/"
FORM = "https://tally.so/r/rDyV1M"
FLAGS = {
    "en": '<svg viewBox="0 0 60 30" width="22" height="11" aria-hidden="true"><path fill="#012169" d="M0 0h60v30H0z"/><path stroke="#fff" stroke-width="6" d="m0 0 60 30M60 0 0 30"/><path stroke="#C8102E" stroke-width="2" d="m0 0 60 30M60 0 0 30"/><path stroke="#fff" stroke-width="10" d="M30 0v30M0 15h60"/><path stroke="#C8102E" stroke-width="6" d="M30 0v30M0 15h60"/></svg>',
    "ro": '<svg viewBox="0 0 30 20" width="18" height="12" aria-hidden="true"><path fill="#002B7F" d="M0 0h10v20H0z"/><path fill="#FCD116" d="M10 0h10v20H10z"/><path fill="#CE1126" d="M20 0h10v20H20z"/></svg>',
}


def on_page_markdown(markdown, page, config, files):
    lang = config["extra"]["preview_locale"]
    if page.file.src_uri == "contribuie.md":
        return markdown
    url = config["site_url"] + page.url
    link = FORM + "?" + urlencode({"page": url})
    message = ("**Have a suggestion for this page?** [Send a correction or proposal]"
               if lang == "en" else "**Ai o sugestie pentru aceasta pagina?** [Trimite o corectura sau o propunere]")
    suffix = ("No GitHub account is required. Suggestions are reviewed before publication."
              if lang == "en" else "Nu este necesar un cont GitHub. Sugestiile sunt verificate inainte de publicare.")
    return markdown.rstrip() + "\n\n---\n\n" + message + f"({link})" + '{: target="_blank" rel="noopener noreferrer" }' + "\n\n" + suffix + "\n"



def localise_english_anchors(output):
    """Give English headings English IDs while retaining historical RO aliases."""
    occupied = set(re.findall(r'\bid="([^"]+)"', output))
    mapping = {}
    pattern = r'(<h([1-6])\b[^>]*\bid=")([^"]+)("[^>]*>)(.*?)(</h\2>)'

    def replace(match):
        opening, _, old, rest, content, closing = match.groups()
        if old in mapping or old.startswith(("__", "s-")):
            return match[0]
        # Material's permalink icon is not part of the heading title.
        label = re.sub(r'<a\b[^>]*class="[^"]*\bheaderlink\b[^"]*"[^>]*>.*?</a>', "", content, flags=re.S)
        label = html.unescape(re.sub(r"<[^>]*>", "", label))
        slug = slugify(label, "-")
        if not slug or slug == old:
            return match[0]
        candidate, n = slug, 1
        while candidate in occupied:
            candidate = f"{slug}-{n}"
            n += 1
        occupied.add(candidate)
        mapping[old] = candidate
        return (opening + html.escape(candidate, quote=True) +
                '" data-ro-anchor="' + html.escape(old, quote=True) + rest +
                '<span id="' + html.escape(old, quote=True) + '" class="section-anchor-alias" aria-hidden="true"></span>' +
                content + closing)

    output = re.sub(pattern, replace, output, flags=re.S)
    # Rendered TOC and permalink expose English fragments; legacy cross-page
    # links remain valid through the aliases, as do existing search index URLs.
    return re.sub(r'href="#([^"]+)"',
                  lambda m: 'href="#' + html.escape(mapping[m[1]], quote=True) + '"' if m[1] in mapping else m[0],
                  output)


def on_post_page(output, page, config):
    lang = config["extra"]["preview_locale"]
    route = page.url.lstrip("/")
    current = ("ro/" if lang == "ro" else "") + route
    links = []
    for code, label in (("en", "English"), ("ro", "Romana")):
        target = ("ro/" if code == "ro" else "") + route
        href = posixpath.relpath(target or ".", current or ".") + "/"
        active = ' aria-current="page"' if code == lang else ""
        links.append(f'<a class="locale-link" href="{html.escape(href)}" hreflang="{code}" lang="{code}" aria-label="{label}"{active}>{FLAGS[code]}<span>{code.upper()}</span></a>')
    selector = '<div class="locale-switch" role="group" aria-label="Language / Limba">' + "".join(links) + "</div>"
    # The Material header contains a nested search-options nav. Inserting
    # after its first closing nav would place the selector inside search.
    pattern = r'(<header\b[^>]*class="[^"]*\bmd-header\b[^"]*"[^>]*>.*?)(</header>)'
    output, count = re.subn(pattern, lambda m: m[1] + selector + m[2], output, count=1, flags=re.S)
    if count != 1:
        raise ValueError("Material header not found")
    publish = config["extra"].get("publication_mode", False)
    head = (
        ('' if publish else '<meta name="robots" content="noindex, nofollow">')
        + "".join(f'<link rel="alternate" hreflang="{code}" href="{html.escape(ROOT + prefix + route)}">'
                   for code, prefix in (("en", ""), ("ro", "ro/"), ("x-default", "")))
        + '<style>html{overflow-x:clip}.md-header{left:0;right:0;max-width:100vw}'
          '.locale-switch{box-sizing:border-box;display:flex;justify-content:flex-end;align-items:center;gap:.2rem;'
          'max-width:88rem;width:100%;margin:0 auto;padding:.1rem .6rem .2rem;color:var(--md-primary-bg-color)}'
          '.locale-link{display:flex;align-items:center;gap:.2rem;padding:.25rem;color:inherit;font-size:.65rem;white-space:nowrap}'
          '.locale-link[aria-current=page]{outline:1px solid currentColor;border-radius:.2rem}'
          '.locale-link:focus-visible{outline:2px solid currentColor}'
          '@media(max-width:35rem){.locale-link{padding:.25rem;gap:.12rem}.locale-link svg{width:15px}.locale-switch{padding-right:.6rem}}'
          '@media(min-width:76.25em){.md-header__inner{padding-right:5.3rem}.locale-switch{position:absolute;'
          'width:auto;right:max(.5rem,calc((100vw - 88rem)/2 + .5rem));bottom:0;height:2.4rem;padding:0}}'
          '</style>'
    )
    if publish:
        banner = ("English translation: structurally validated; independent editorial review pending."
                  if lang == "en" else "")
    else:
        banner = ("Unpublished translation preview" if lang == "en" else "Previzualizare bilingva nepublicata")
    if lang == "en":
        output = localise_english_anchors(output)
    script = ('<script>document.addEventListener("click",function(e){'
              'const a=e.target.closest(".locale-link");if(!a||!location.hash)return;'
              'let id;try{id=decodeURIComponent(location.hash.slice(1))}catch(_){a.hash=location.hash;return;}'
              'const target=document.getElementById(id);'
              'a.hash=(target&&a.hreflang==="ro"&&target.dataset.roAnchor)||location.hash;'
              '});</script>')
    # Prominent label on the preview, without changing production templates.
    notice = f'<div role="note" style="padding:.2rem;text-align:center;font-size:.65rem;background:#f1c97c;color:#162339">{banner}</div>'
    if banner:
        output = re.sub(r'(<header\b[^>]*>)', lambda m: m[1] + notice, output, count=1)
    return output.replace("</head>", head + "</head>", 1).replace("</body>", script + "</body>", 1)
