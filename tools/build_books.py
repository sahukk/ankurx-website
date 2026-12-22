"""AnkurX Books section (/books/): one shared header, menu and footer line for every page of the section.

To add a menu item: add a line to MENU, create books/<name>/index.html (copy an existing page), then run
    python3 tools/build_books.py
Pages are found automatically (books/**/index.html that contain a <header>)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MENU = [  # (address, label)
    ("/books/", "Books Home"),
    ("/books/guidelines/", "Guidelines for Authors"),
    ("/books/rules/", "Rules and Policies"),
    ("/books/agreement/", "Author Agreement"),
]
CSS = """<style id="books-nav">
.blogo-t{font-family:var(--brand);font-weight:800;font-size:1.4rem;letter-spacing:-.02em;line-height:1}
.blogo-t b{color:var(--x)}.blogo-t i{font-style:normal;color:var(--leaf)}
nav.bnav{gap:6px}
nav.bnav a{border:1px solid var(--line);background:var(--paper);color:var(--ink);font-weight:700;font-size:.92rem;padding:5px 13px}
nav.bnav a:hover{border-color:var(--leaf)}
nav.bnav a[aria-current="page"]{background:var(--ink);color:var(--ground);border-color:var(--ink)}
nav.bnav a.home{background:transparent;border-color:var(--leaf);color:var(--leaf)}
@media (max-width:520px){nav.bnav a{padding:5px 11px;font-size:.88rem}}
</style>"""

def header(url):
    items = "\n".join(
        f'      <a href="{u}"{" aria-current=" + chr(34) + "page" + chr(34) if u == url else ""}>{t}</a>' for u, t in MENU)
    return f"""<header>
  <div class="wrap top">
    <a class="logo" href="/books/" aria-label="AnkurX Books home"><svg aria-hidden="true"><use href="#sprout"/></svg><span class="blogo-t">Ankur<b>X</b> <i>Books</i></span></a>
    <nav class="bnav" aria-label="AnkurX Books">
{items}
      <a class="home" href="/">← AnkurX Home</a>
    </nav>
  </div>
</header>"""

def main():
    for f in sorted((ROOT / "books").rglob("index.html")):
        s = f.read_text(encoding="utf-8")
        if "<header>" not in s:
            continue
        rel = f.parent.relative_to(ROOT).as_posix()
        s = re.sub(r"<header>.*?</header>", lambda m: header(f"/{rel}/"), s, count=1, flags=re.S)
        s = re.sub(r'<style id="books-nav">.*?</style>\n?', "", s, flags=re.S)
        s = s.replace("</head>", CSS + "\n</head>", 1)
        s = s.replace("<div><b>AnkurX™</b> · खबर भी, समझ भी<br>", '<div><b>AnkurX Books™</b> · the book section of <a href="/">AnkurX™</a><br>', 1)
        f.write_text(s, encoding="utf-8")
        print("built", rel)

if __name__ == "__main__":
    main()
