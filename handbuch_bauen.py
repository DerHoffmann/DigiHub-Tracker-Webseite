"""Baut webseite/handbuch.html aus docs/Handbuch.md und webseite/datenschutz.html aus webseite/datenschutz.md. Kopf, Fuss und Farben kommen aus webseite/index.html.

Nach jeder Aenderung am Handbuch, an datenschutz.md oder an index.html einmal ausfuehren:  python webseite/handbuch_bauen.py
"""
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
STYLE = """
html{scroll-behavior:auto}
.hb{display:grid;grid-template-columns:270px minmax(0,1fr);gap:clamp(24px,4vw,64px);align-items:start}
.hb aside{position:sticky;top:76px;max-height:calc(100vh - 92px);overflow:auto;padding-right:8px;font-size:16px}
.hb aside a{display:block;padding:5px 0;text-decoration:none}.hb aside a:hover{text-decoration:underline}
.hb aside .k{font-weight:700;margin-top:12px}.hb aside .u{padding-left:14px;color:var(--mut)}
.hb article>*{max-width:78ch}.hb article>.breit{max-width:none}
.hb h2{margin:64px 0 0;padding-top:20px;border-top:3px solid var(--red);font-size:clamp(26px,3vw,34px)}.hb h2:first-of-type{margin-top:32px}
.hb h3{margin:40px 0 0;font-size:24px}.hb h4{margin:28px 0 0;font-size:19px}
.hb ul,.hb ol{margin:12px 0 0;padding-left:24px}.hb li>ul,.hb li>ol{margin-top:4px}
.hb code{font:14.5px/1.5 Consolas,Menlo,monospace;background:var(--soft);padding:1px 5px;border-radius:4px;overflow-wrap:anywhere}
.hb pre{margin:14px 0 0;background:var(--soft);border-radius:8px;padding:14px 16px;overflow-x:auto}.hb pre code{padding:0;background:none;overflow-wrap:normal}
.hb blockquote{margin:16px 0 0;padding:2px 0 14px 18px;border-left:4px solid var(--red)}
.breit{overflow-x:auto;margin-top:16px}.breit table{border-collapse:collapse;width:100%;font-size:16px}
.breit th,.breit td{text-align:left;vertical-align:top;padding:9px 18px 9px 0;border-top:1px solid var(--line)}.breit thead th{border-top:0;border-bottom:2px solid var(--ink)}
.hb summary{display:none}
@media(max-width:820px){.hb{grid-template-columns:minmax(0,1fr)}.hb aside{position:static;max-height:none;padding:0}
.hb summary{display:block;cursor:pointer;font-weight:700;padding:13px 16px;border:2px solid var(--ink);border-radius:6px}.hb aside a{padding:9px 0}.hb aside .u{padding-left:14px}}
"""


def inline(text):
    """`Code`, **fett**, *kursiv* und [Links](#ziel); alles andere wird unschaedlich gemacht."""
    codes = []

    def keep(m):
        codes.append("<code>" + html.escape(m.group(1), quote=False) + "</code>")
        return f"\0{len(codes) - 1}\0"

    text = html.escape(re.sub(r"`([^`]+)`", keep, text), quote=False)
    text = re.sub(r"\[([^\]]+)\]\((#[^)\s]*|https?://[^)\s]+)\)", lambda m: f'<a href="{html.escape(m.group(2))}">{m.group(1)}</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*([^*\s][^*]*)\*", r"<em>\1</em>", text)
    return re.sub("\0(\\d+)\0", lambda m: codes[int(m.group(1))], text)


def slug(title, seen):
    """Sprungziel wie auf GitHub: gleiche Ueberschriften bekommen -1, -2, ..."""
    s = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
    n = seen.get(s, -1) + 1
    seen[s] = n
    return f"{s}-{n}" if n else s


def lists(lines):
    """Aufzaehlungen, auch verschachtelt (nach Einrueckung)."""
    out, stack = [], []
    for line in lines:
        m = re.match(r"( *)(-|\d+\.) (.*)", line)
        if not m:
            out[-1] += " " + inline(line.strip())
            continue
        depth, tag = len(m.group(1)), "ul" if m.group(2) == "-" else "ol"
        while stack and stack[-1][0] > depth:
            out.append(f"</li></{stack.pop()[1]}>")
        if stack and stack[-1][0] == depth:
            out.append("</li>")
        else:
            stack.append((depth, tag))
            out.append(f"<{tag}>")
        out.append("<li>" + inline(m.group(3)))
    while stack:
        out.append(f"</li></{stack.pop()[1]}>")
    return "".join(out)


def cells(row):
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))]


def convert(md):
    """-> {"english": (html, inhalt), "deutsch": ...}. Ueberschriften ruecken eine Ebene hoch, den Titel setzt build()."""
    seen, parts, cur, lines, i = {}, {}, None, md.replace("\r\n", "\n").split("\n"), 0
    while i < len(lines):
        line = lines[i]
        head = re.match(r"(#+) (.*)", line)
        if head:
            level, title, i = len(head.group(1)), head.group(2), i + 1
            ident = slug(title, seen)
            if level == 2:
                cur = parts.setdefault(ident, ([], []))
            elif cur is not None and title in ("Contents", "Inhalt"):        # steht schon links als Liste
                while i < len(lines) and not lines[i].startswith("#"):
                    i += 1
            elif cur is not None:
                cur[0].append(f'<h{level - 1} id="{ident}">{inline(title)}</h{level - 1}>')
                if level <= 4:
                    cur[1].append(f'<a class="{"k" if level == 3 else "u"}" href="#{ident}">{inline(title)}</a>')
            continue
        if cur is None or not line.strip() or line.startswith(("---", "<a id=")):
            i += 1
            continue
        start = i
        if line.startswith("```"):
            i += 1
            while not lines[i].startswith("```"):
                i += 1
            cur[0].append("<pre><code>" + html.escape("\n".join(lines[start + 1:i]), quote=False) + "</code></pre>")
            i += 1
            continue
        if line.startswith("|"):
            while i < len(lines) and lines[i].startswith("|"):
                i += 1
            row = lambda r, t: "<tr>" + "".join(f"<{t}>{inline(c)}</{t}>" for c in cells(r)) + "</tr>"
            cur[0].append(f'<div class="breit"><table><thead>{row(lines[start], "th")}</thead><tbody>{"".join(row(r, "td") for r in lines[start + 2:i])}</tbody></table></div>')
            continue
        is_list = re.match(r" *(-|\d+\.) ", line)
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(("#", "|", "```")) \
                and (is_list or i == start or not re.match(r"(-|\d+\.) ", lines[i])):
            i += 1
        block = lines[start:i]
        if is_list:
            cur[0].append(lists(block))
        elif line.startswith(">"):
            cur[0].append("<blockquote><p>" + inline(" ".join(b.lstrip("> ") for b in block)) + "</p></blockquote>")
        else:
            cur[0].append("<p>" + inline(" ".join(block)) + "</p>")
    return {k: ("\n".join(a), "\n".join(b)) for k, (a, b) in parts.items()}


SEITEN = {"handbuch": ("Handbuch", "Manual", "docs/Handbuch.md", "Handbuch zum DigiHub Tracker: installieren, Räume einrichten, bedienen."),
          "datenschutz": ("Datenschutz", "Privacy", "webseite/datenschutz.md", "Datenschutzerklärung der Webseite zum DigiHub Tracker.")}


def build(index, md, name):
    de, en, quelle, zweck = SEITEN[name]
    cut = lambda a, b: index[index.index(a):index.index(b, index.index(a)) + len(b)]
    outer = lambda t: re.sub(r'href="#', 'href="index.html#', t)
    header = outer(cut("<header>", "</header>")).replace(f'href="{name}.html"', f'href="{name}.html" aria-current="page"')
    words = cut('<script id="sprache">', "</script>")
    footer = outer(cut("<footer", "</footer>"))
    icon = cut('<link rel="icon"', ">")
    style = cut("<style>", "</style>").replace("</style>", STYLE + "</style>")
    body = ""
    for key, lang, title, toc, other in (("deutsch", "de", de, "Inhalt", ""), ("english", "en", en, "Contents", " hidden")):
        text, menu = convert(md)[key]
        body += f"""<section class="band teil" id="{key}" lang="{lang}"{other}><div class="in hb">
<aside><details open><summary>{toc}</summary><nav style="display:block" aria-label="{toc}">{menu}</nav></details></aside>
<article><h1>{title}</h1>
{text}
</article></div></section>
"""
    return f"""<!DOCTYPE html>
<!-- Erzeugt von handbuch_bauen.py aus {quelle}. Nicht von Hand aendern. -->
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{de} · DigiHub Tracker</title>
{icon}
<meta name="description" content="{zweck}">
<meta name="robots" content="noindex">
{style}
</head>
<body>
{header}
<main>
{body}</main>
{footer}
{words}
<script>
{{
/* Ein Sprungziel bestimmt die Sprache. Der Knopf oben wechselt zur selben Stelle in der anderen Sprache */
const teile=[...document.querySelectorAll(".teil")],koepfe=t=>[...t.querySelectorAll("h2,h3,h4")];
const ziel=()=>document.getElementById(decodeURIComponent(location.hash.slice(1)));
const springe=()=>{{const z=ziel(),t=z&&z.closest(".teil");if(!t)return;if(t.lang!==SPRACHE)sprache(t.lang);z===t?scrollTo(0,0):z.scrollIntoView()}};
addEventListener("sprache",e=>{{const alt=teile.find(x=>!x.hidden),neu=teile.find(x=>x.lang===SPRACHE);if(alt===neu)return;
  const nr=koepfe(alt).filter(h=>h.getBoundingClientRect().top<120).length-1;alt.hidden=true;neu.hidden=false;
  if(e.detail){{history.replaceState(null,"",location.pathname);nr<0?scrollTo(0,0):koepfe(neu)[nr]?.scrollIntoView()}}}});
addEventListener("hashchange",springe);addEventListener("DOMContentLoaded",()=>setTimeout(springe));
/* Am Handy ist das Inhaltsverzeichnis zugeklappt und schliesst nach der Wahl */
if(matchMedia("(max-width:820px)").matches)for(const d of document.querySelectorAll(".hb details")){{d.open=false;d.addEventListener("click",e=>{{if(e.target.closest("a"))d.open=false}})}}
}}
</script>
</body>
</html>
"""


if __name__ == "__main__":
    read = lambda *p: open(os.path.join(HERE, *p), encoding="utf-8").read()
    for name, seite in SEITEN.items():
        page = build(read("index.html"), read("..", seite[2]), name)
        with open(os.path.join(HERE, name + ".html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(page)
        ids = set(re.findall(r'id="([^"]+)"', page))
        bad = sorted({a for a in re.findall(r'href="#([^"]+)"', page) if a not in ids})
        print(name + ".html gebaut,", len(page) // 1024, "KB" + (f" - tote Links: {bad}" if bad else ", alle Links stimmen"))
