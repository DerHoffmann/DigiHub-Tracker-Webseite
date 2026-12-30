"""Baut handbuch.html, midi-handbuch.html, midi-tool.html und datenschutz.html. Kopf, Fuss und Farben kommen aus index.html.

Die Texte liegen in quellen/ (Handbuch.md, midi-handbuch/, midi-tool.html) und in datenschutz.md. Nach jeder Aenderung daran oder an index.html:
  python handbuch_bauen.py
Neues Handbuch aus dem Tracker-Projekt uebernehmen und bauen:
  python handbuch_bauen.py --tracker
Neues Handbuch vom Remote Midi Tool uebernehmen (Texte, Bilder, PDFs) und bauen:
  python handbuch_bauen.py "<Ordner handbuch des Tools>"
"""
import glob
import html
import os
import re
import shutil
import sys

from tracker import TRACKER

HERE = os.path.dirname(os.path.abspath(__file__))
STYLE = """
html{scroll-behavior:auto}
.hb{display:grid;grid-template-columns:270px minmax(0,1fr);gap:clamp(24px,4vw,64px);align-items:start}
.hb aside{position:sticky;top:76px;max-height:calc(100vh - 92px);overflow:auto;padding-right:8px;font-size:16px}
.hb aside a[hidden]{display:none!important}.hb aside a{display:block;padding:5px 0;text-decoration:none}.hb aside a:hover{text-decoration:underline}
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
.suche{padding-top:4px}
.suche label{display:block;font-weight:700}.suche input{width:100%;min-height:44px;margin-top:4px;padding:0 12px;border:2px solid var(--ink);border-radius:6px;background:#fff;color:var(--ink);font:inherit}.suche p{margin:6px 0 0;color:var(--mut)}
@media(max-width:820px){.hb{grid-template-columns:minmax(0,1fr)}.hb aside{position:static;max-height:none;padding:0}
.hb summary{display:block;cursor:pointer;font-weight:700;padding:13px 16px;border:2px solid var(--ink);border-radius:6px} .suche{padding-top:14px}.hb aside a{padding:11px 0}.hb aside .u{padding-left:14px}
.hb summary::after{content:"";float:right;width:9px;height:9px;margin:5px 4px 0 0;border:solid var(--ink);border-width:0 2.5px 2.5px 0;transform:rotate(45deg)}.hb details[open] summary::after{margin-top:10px;transform:rotate(225deg)}}
@media(max-width:560px){.hb h2{margin-top:48px}.breit table{font-size:15.5px}.breit th,.breit td{padding:9px 10px 9px 0;hyphens:auto;overflow-wrap:break-word}.breit td:last-child,.breit th:last-child{padding-right:0}.viele thead{display:none}.viele tr{display:block;padding:10px 0;border-top:1px solid var(--line)}.viele tr:first-child{border-top:2px solid var(--ink)}.viele td{display:block;border:0;padding:3px 0}.viele td::before{content:attr(data-t) ": ";font-weight:700}
.hb pre{padding:12px}.hb pre code{font-size:13.5px}}
"""
MIDI_STYLE = """
.hb .tipp,.hb .achtung{margin:18px 0 0;padding:12px 18px;border-left:4px solid var(--ink);background:var(--soft)}.hb .achtung{border-color:var(--red)}
.hb .stand{color:var(--mut)}.hb .pdf{margin-top:20px}.hb .pdf .btn{background:var(--red);color:#fff}
.weg{display:flex;align-items:stretch;gap:14px;margin-top:20px;text-align:center}.weg div{flex:1;border:2px solid var(--ink);border-radius:8px;padding:14px}.weg i{align-self:center;font-style:normal;font-weight:700;color:var(--red)}.weg b{display:block}
.bilder{display:flex;flex-wrap:wrap;gap:24px;margin-top:20px}.bilder figure{margin:0;flex:0 1 310px}.bilder img{display:block;width:100%;height:auto;border-radius:8px}.bilder figcaption{margin-top:6px;font-size:15px;color:var(--mut)}
.pult{display:grid;grid-template-columns:repeat(8,1fr) 26px;gap:7px;width:620px;padding:18px;border-radius:10px;background:#14181f}
.pult span{display:flex;align-items:center;justify-content:center;height:42px;border-radius:5px;background:#2b3240;color:#fff;font-size:13px;font-weight:700;line-height:1.05;text-align:center}
.pult .r{width:22px;height:22px;border-radius:50%;align-self:center;background:#1f5b38}.pult .b{height:18px;border-radius:9px;background:#6b2430}
.pult .start{background:#167a41}.pult .stop{background:#c62838}.pult .s{background:#2f5fd8}.pult .z{background:#b0560f}.pult .f{background:#8b2d38}.pult .w{background:#7d6b10}.pult .e{background:#27438f}.pult .frei{background:#e8ecf2;color:#222}
.ringe{display:flex;flex-wrap:wrap;gap:24px;margin-top:20px}.ringe figure{margin:0;flex:0 1 310px}.ringe figcaption{margin-top:10px}.ringe .btn{flex:none;margin:0}.ringe .halt{flex-basis:100%}
.ring{display:grid;grid-template-columns:repeat(8,1fr);gap:5px;padding:14px;border-radius:10px;background:#18191c}.ring i{aspect-ratio:1;border-radius:4px;background:#2c2e33}.ring .a{background:#28d7ff}.ring .b{background:#2a8195}.ring .c{background:#2f4395}.ring .d{background:#2d375e}.ring.lila .a{background:#ff50c8}.ring.lila .b{background:#953e7a}.ring.lila .c{background:#613495}.ring.lila .d{background:#452f5e}
@media(max-width:560px){.ringe figure{flex-basis:100%}.weg{flex-direction:column;gap:8px}.bilder figure{flex-basis:100%}.hb .pdf .btn{width:100%;justify-content:center}
.pult{grid-template-columns:repeat(8,minmax(0,1fr)) 12px;gap:3px;width:100%;padding:8px}.pult span{height:34px;font-size:10px;border-radius:4px}.pult .r{width:12px;height:12px}.pult .b{height:10px}
.pult span:nth-child(-n+8){height:70px;font-size:12px;writing-mode:vertical-rl;transform:rotate(180deg)}}
"""
TOOL_STYLE = """
.hero::before{display:none}
.hero .in.tool{grid-template-columns:minmax(0,1fr) minmax(0,320px);gap:clamp(24px,6vw,96px)}
.tool video{display:block;width:100%;aspect-ratio:9/16;border-radius:6px;background:var(--red)}.tool .plan p{margin:8px 2px 0;font-size:15px}
#midi-dl{margin-top:20px}
@media(max-width:700px){.hero .in.tool{grid-template-columns:minmax(0,1fr)}.tool .plan{width:100%;max-width:344px;margin:auto}}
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
            titel = cells(lines[start])
            if len(titel) > 3:                             # am Handy steht jede Zeile untereinander, mit dem Spaltentitel davor
                row = lambda r, t: "<tr>" + "".join(f'<{t} data-t="{html.escape(n)}">{inline(c)}</{t}>' for n, c in zip(titel, cells(r))) + "</tr>"
            cur[0].append(f'<div class="breit{" viele" if len(titel) > 3 else ""}"><table><thead>{row(lines[start], "th")}</thead><tbody>{"".join(row(r, "td") for r in lines[start + 2:i])}</tbody></table></div>')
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


SEITEN = {"handbuch": ("Handbuch", "Manual", "quellen/Handbuch.md", "Handbuch zum DigiHub Tracker: installieren, Räume einrichten, bedienen."),
          "datenschutz": ("Datenschutz", "Privacy", "datenschutz.md", "Datenschutzerklärung der Webseite zum DigiHub Tracker."),
          "midi-handbuch": ("MIDI-Tool: Handbuch", "MIDI tool: Manual", "quellen/midi-handbuch", "Handbuch zum Remote Midi Tool: MIDI-Pulte in den Räumen einrichten und bedienen."),
          "midi-tool": ("Remote Midi Tool", "Remote Midi Tool", "quellen/midi-tool.html", "Remote Midi Tool: den DigiHub Tracker mit einem MIDI-Pult steuern. Video, Download und Handbuch.")}
# Zeile unter dem Titel. Der Mac-Hinweis stimmt vor und nach der Veroeffentlichung von 1.10
MIDI_KOPF = {"de": ("Beschreibt Programmversion {0} und Tracker {1}. Für den Mac gibt es das Programm ab Version 1.10.", "Handbuch als PDF", "DE", r"Kapitel (\d+)"),
             "en": ("Describes program version {0} and tracker {1}. The program is available for the Mac from version 1.10.", "Manual as PDF", "EN", r"chapter (\d+)")}


def pult(namen):
    """Das Bild vom APC mini mk2 mit der Startbelegung, im Tool zeichnet es pult.js."""
    start, stop, f, w, e, frei, szene, zone = namen
    oben = [("start", start), ("stop", stop), ("", ""), ("", ""), ("f", f), ("w", w), ("e", e), ("frei", frei)]
    feld = ""
    for r in range(8):
        for c in range(8):
            k, t = oben[c] if r == 0 else ("s", f"{szene} {c + 1}") if r == 1 and c < 5 else ("z", f"{zone} {c + 1}") if r == 4 and c < 6 else ("", "")
            feld += f'<span class="{k}">{t}</span>'
        feld += '<span class="r"></span>'
    feld += '<span class="b"></span>' * 8
    return f'<div class="breit" tabindex="0" role="img" aria-label="Akai APC mini mk2: {", ".join(namen)}"><div class="pult">{feld}</div></div>'


def midi(quelle, lang):
    """de.html / en.html des Tools -> (html, inhalt) im Aufbau dieser Seite. Englische Sprungziele heissen en-k1, ..."""
    stand, pdf, kurz, kapitel = MIDI_KOPF[lang]
    vor = "" if lang == "de" else "en-"
    version = re.search(r"version ([\d.]+)", quelle, re.I).group(1)
    tracker = re.search(r"DigiHub Tracker ([\d.]+\d)", quelle).group(1)
    tipp = re.search(r'<div class="tipp">.*?</div>(?=</section>)', quelle, re.S).group(0)      # "Wo anfangen?" aus dem Inhalt
    text, menu = "", ""
    for nr, inhalt in re.findall(r'<section id="k(\d+)"[^>]*>(.*?)</section>', quelle, re.S):
        zahl = [0]

        def kopf(m):
            unter = m.group(1) == "2"
            zahl[0] += unter
            ident = f"{vor}k{nr}" + (f"-{zahl[0]}" if unter else "")
            nonlocal menu
            menu += f'<a class="{"u" if unter else "k"}" href="#{ident}">{m.group(2)}</a>'
            return f'<h{3 if unter else 2} id="{ident}">{m.group(2)}</h{3 if unter else 2}>'

        text += re.sub(r"<h([12])>(.*?)</h\1>", kopf, inhalt) + "\n"
    text = tipp + text
    text = re.sub(kapitel, lambda m: f'<a href="#{vor}k{m.group(1)}">{m.group(0)}</a>', text)
    text = re.sub(r'<div class="pult"[^>]*data-t="([^"]+)"></div>', lambda m: pult(m.group(1).split("|")), text)
    text = text.replace("<table>", '<div class="breit"><table>').replace("</table>", "</table></div>")
    text = re.sub(r"<pre>(.*?)</pre>", r"<pre><code>\1</code></pre>", text, flags=re.S)
    text = re.sub(r'<img src="bilder/([^"]+)">(<figcaption>)(.*?)<', r'<img src="midi/\1" width="1040" height="1412" alt="\3">\2\3<', text)
    text = re.sub(r"&(?!\w+;|#)", "&amp;", text)
    datei = os.path.basename(glob.glob(os.path.join(HERE, "midi", f"*_{kurz}.pdf"))[0])
    return (f'<p class="stand">{stand.format(version, tracker)}</p><p class="pdf"><a class="btn" href="midi/{datei}">{pdf}</a></p>\n' + text, menu)


def uebernehmen(ordner):
    """Handbuch des Tools hierher kopieren."""
    for muster, ziel in (("??.html", os.path.join(HERE, "quellen", "midi-handbuch")), ("bilder/*.png", os.path.join(HERE, "midi")), ("*.pdf", os.path.join(HERE, "midi"))):
        os.makedirs(ziel, exist_ok=True)
        dateien = glob.glob(os.path.join(glob.escape(ordner), muster))
        if not dateien:
            sys.exit(f"In {ordner} fehlt {muster}")
        for d in dateien:
            shutil.copyfile(d, os.path.join(ziel, os.path.basename(d)))


HANDBUCH_SKRIPT = """<script>
{
/* Ein Sprungziel bestimmt die Sprache. Der Knopf oben wechselt zur selben Stelle in der anderen Sprache */
const teile=[...document.querySelectorAll(".teil")],koepfe=t=>[...t.querySelectorAll("h2,h3,h4")];
const ziel=()=>document.getElementById(decodeURIComponent(location.hash.slice(1)));
const springe=()=>{const z=ziel(),t=z&&z.closest(".teil");if(!t)return;if(t.lang!==SPRACHE)sprache(t.lang);z===t?scrollTo(0,0):z.scrollIntoView()};
addEventListener("sprache",e=>{const alt=teile.find(x=>!x.hidden),neu=teile.find(x=>x.lang===SPRACHE);if(alt===neu)return;
  const nr=koepfe(alt).filter(h=>h.getBoundingClientRect().top<120).length-1;alt.hidden=true;neu.hidden=false;
  if(e.detail){history.replaceState(null,"",location.pathname);nr<0?scrollTo(0,0):koepfe(neu)[nr]?.scrollIntoView()}});
addEventListener("hashchange",springe);addEventListener("DOMContentLoaded",()=>setTimeout(springe));
/* Am Handy ist das Inhaltsverzeichnis zugeklappt und schliesst nach der Wahl */
const schmal=matchMedia("(max-width:820px)"),falten=()=>{for(const d of document.querySelectorAll(".hb details"))d.open=!schmal.matches};
falten();schmal.addEventListener("change",falten);
for(const d of document.querySelectorAll(".hb details"))d.addEventListener("click",e=>{if(schmal.matches&&e.target.closest("a"))d.open=false});
/* Der Ring auf dem Pult, gerechnet wie in pult/warten.py des Tools: 2 Tasten je Sekunde, Schweif 2,4 Tasten, 1,2 s Pause */
for(const g of document.querySelectorAll(".ringe")){
  const de=g.closest(".teil").lang==="de",weg=n=>Math.hypot(n%8-3.5,(n>>3)-3.5)-Math.SQRT1_2,dauer=(weg(0)+2.4)/2+1.2;
  let an=!matchMedia("(prefers-reduced-motion:reduce)").matches,da=false,t=1.25,uhr=0;
  const male=()=>{const r=t%dauer*2;for(const ring of g.querySelectorAll(".ring"))[...ring.children].forEach((f,n)=>{const w=weg(n),h=r-w;f.className=h<0||h>=2.4?"":h<1?(w<1.2?"a":"b"):h<1.7?"c":"d"})};
  const zeile=document.createElement("div"),knopf=document.createElement("button");zeile.className="halt";knopf.className="btn";knopf.type="button";zeile.append(knopf);g.append(zeile);
  const los=()=>{clearInterval(uhr);if(an&&da)uhr=setInterval(()=>{t+=.05;male()},50);knopf.textContent=an?(de?"Animation anhalten":"Pause animation"):(de?"Animation abspielen":"Play animation")};
  knopf.onclick=()=>{an=!an;los()};new IntersectionObserver(e=>{da=e[e.length-1].isIntersecting;los()}).observe(g);los()}
/* Suche: im Inhaltsverzeichnis bleiben nur die Abschnitte stehen, in denen alle Woerter vorkommen */
for(const t of teile){const feld=t.querySelector(".suche input");if(!feld)continue;
  const links=[...t.querySelectorAll("aside nav a")],texte=new Map;let id="";
  for(const e of t.querySelector("article").children){if(e.id&&links.some(a=>a.hash==="#"+encodeURIComponent(e.id)||a.getAttribute("href")==="#"+e.id))id=e.id;texte.set(id,(texte.get(id)||"")+" "+e.textContent.toLowerCase())}
  feld.oninput=()=>{const w=feld.value.toLowerCase().split(/\\s+/).filter(Boolean);let n=0;
    for(const a of links){const da=w.every(x=>(texte.get(a.getAttribute("href").slice(1))||"").includes(x));a.hidden=!da;n+=da}
    t.querySelector(".suche p").textContent=!w.length?"":n?tr(n+(n===1?" Abschnitt":" Abschnitte"),n+(n===1?" section":" sections")):tr("Nichts gefunden. Versuch ein anderes Wort.","Nothing found. Try another word.")}}
}
</script>"""


def build(index, md, name):
    de, en, quelle, zweck = SEITEN[name]
    cut = lambda a, b: index[index.index(a):index.index(b, index.index(a)) + len(b)]
    outer = lambda t: re.sub(r'href="#', 'href="index.html#', t)
    header = outer(cut("<header>", "</header>")).replace(f'href="{name}.html"', f'href="{name}.html" aria-current="page"')
    if name == "midi-handbuch":
        header = header.replace('href="midi-tool.html"', 'href="midi-tool.html" aria-current="true"')
    words = cut('<script id="sprache">', "</script>")
    footer = outer(cut("<footer", "</footer>"))
    entwurf = re.search(r'<div class="note">.*?</div>\n', index)      # Streifen und noindex gibt es nur, solange index.html sie hat
    entwurf = entwurf.group(0) if entwurf else ""
    robots = '<meta name="robots" content="noindex">\n' if '<meta name="robots" content="noindex">' in index else ""
    icon = cut('<link rel="icon"', ">")
    style = cut("<style>", "</style>").replace("</style>", (TOOL_STYLE if name == "midi-tool" else STYLE + (MIDI_STYLE if name == "midi-handbuch" else "")) + "</style>")
    body, skript = "", ""
    if name == "midi-tool":                      # deutsche Texte stehen in der Quelle, die englischen im Woerterbuch von index.html
        body, skript = md.split("<script>", 1)
        skript = "<script>" + skript.rstrip()
        fehlt = [t for t in (" ".join(html.unescape(x).split()) for x in re.findall(r">([^<]+)<", body)) if re.search(r"[a-zäöü]{3}", t) and f'"{t}":' not in words]
        print("ohne Englisch:", fehlt)
    for key, lang, title, toc, other in (("deutsch", "de", de, "Inhalt", ""), ("english", "en", en, "Contents", " hidden")) if not body else ():
        text, menu = midi(md[lang], lang) if name == "midi-handbuch" else convert(md)[key]
        if name == "handbuch":
            text = ('<p>Das Remote Midi Tool hat ein <a href="midi-handbuch.html">eigenes Handbuch</a>.</p>\n' if lang == "de" else
                    '<p>The Remote Midi Tool has <a href="midi-handbuch.html">its own manual</a>.</p>\n') + text
        suche = "" if name == "datenschutz" else (f'<div class="suche"><label>{"Im Handbuch suchen" if lang == "de" else "Search the manual"}'
                                                  '<input type="search" autocomplete="off"></label><p role="status"></p></div>')
        body += f"""<section class="band teil" id="{key}" lang="{lang}"{other}><div class="in hb">
<aside><details open><summary>{toc}</summary>{suche}<nav style="display:block" aria-label="{toc}">{menu}</nav></details></aside>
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
{robots}<meta name="theme-color" content="#c9291f">
<meta property="og:type" content="website">
<meta property="og:title" content="{de} · DigiHub Tracker">
<meta property="og:description" content="{zweck}">
{style}
</head>
<body>
<a class="sprung" href="#hauptteil">Zum Inhalt springen</a>
{entwurf}{header}
<main id="hauptteil" tabindex="-1">
{body}</main>
{footer}
{words}
{skript or HANDBUCH_SKRIPT}
</body>
</html>
"""


if __name__ == "__main__":
    if sys.argv[1:] == ["--tracker"]:
        shutil.copyfile(os.path.join(TRACKER, "docs", "Handbuch.md"), os.path.join(HERE, "quellen", "Handbuch.md"))
    elif len(sys.argv) > 1:
        uebernehmen(sys.argv[1])
    read = lambda *p: open(os.path.join(HERE, *p), encoding="utf-8").read()
    for name, seite in SEITEN.items():
        quelle = {k: read(seite[2], k + ".html") for k in ("de", "en")} if name == "midi-handbuch" else read(seite[2])
        page = build(read("index.html"), quelle, name)
        with open(os.path.join(HERE, name + ".html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(page)
        ids = set(re.findall(r'id="([^"]+)"', page))
        bad = sorted({a for a in re.findall(r'href="#([^"]+)"', page) if a not in ids})
        print(name + ".html gebaut,", len(page) // 1024, "KB" + (f" - tote Links: {bad}" if bad else ", alle Links stimmen"))
