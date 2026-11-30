"""Turn the Case 3 report into one HTML page, ready to be laid out as A4 pages. Called by make_pdf.py.

The page holds a front page, a contents page, Parts A and B from report/ (Part A joins part_a.md, part_a1.md
and part_a2.md), one merged reference list and, if given, a notebook as an appendix.
- WebKit (macOS): 1 CSS px = 1 pt, so the page is 595 x 842 px (A4), and paginate.js splits it into pages.
- Browser (Chrome or Edge): the lengths are written in pt, and the browser's print engine makes the pages."""
import html
import json
import re

# (letter, files in report/, title used when the files have no "# Part X – Title" line)
PARTS = [
    ("A", ["part_a.md", "part_a1.md", "part_a2.md"], "Levels of automation"),
    ("B", ["part_b.md"], "Process patterns for autonomous systems"),
]
FILES = [name for _, files, _ in PARTS for name in files]

toc = []  # (level, number, title, id) in reading order
figures = []  # (label, title, id) of every captioned figure, for the list of figures
refs = []  # reference list entries of all parts, merged into one list at the end

CSS = """
html { font-size: 11px; }
body { width: 595px; box-sizing: border-box; padding: 64px 72px 0; margin: 0; position: relative;
       font-family: Charter, Georgia, serif; font-size: 1rem; line-height: 1.45; color: #1d1d1d; background: #fff; }
h1, h2, h3, table, figcaption, .tcap, .toc, .uni, .team, .prompt { font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; }
h1 { font-size: 1.75rem; font-weight: 500; line-height: 1.2; margin: 0 0 1.3rem; padding: 0.1rem 0 0.1rem 0.65rem; border-left: 4px solid #84b819; }
h2 { font-size: 1.22rem; font-weight: 500; line-height: 1.25; margin: 1.7rem 0 0.6rem; }
h3 { font-size: 1.05rem; font-weight: 500; margin: 1.3rem 0 0.4rem; }
h3.newpage { font-size: 1.3rem; margin-top: 0; padding-bottom: 0.3rem; border-bottom: 1px solid #cdd7b8; }
.num { color: #4d6f12; }
p { margin: 0 0 0.7rem; }
ul, ol { margin: 0 0 0.8rem; padding-left: 1.3rem; }
li { margin: 0.22rem 0; }
li > ul, li > ol { margin: 0.2rem 0 0; }
code { font-family: Menlo, Consolas, "DejaVu Sans Mono", monospace; font-size: 0.8em; background: #f3f6ec; padding: 0 0.2em; }
a { color: #4d6f12; text-decoration: none; }
hr { border: 0; border-top: 0.5px solid #cdd7b8; margin: 0.9rem 0; }
blockquote { margin: 0.6rem 0 1rem; padding: 0.55rem 0.8rem 0.05rem; border-left: 3px solid #84b819; background: #f6f8f1; }
blockquote ul { margin-bottom: 0.65rem; }
figure { margin: 1rem 0 1.2rem; text-align: center; }
figure img { max-width: 100%; max-height: 330px; }
figure img[src$="_page.svg"], figure img[src$="_wide.svg"] { max-width: none; max-height: none; width: 535px; height: auto; margin-left: -42px; margin-right: -42px; }
figcaption { font-size: 0.86rem; line-height: 1.35; color: #444; text-align: left; margin-top: 0.45rem; }
figcaption strong, .tcap strong { color: #4d6f12; font-weight: 500; }
table { border-collapse: collapse; width: 100%; font-size: 0.8rem; line-height: 1.3; margin: 0.4rem 0 1.1rem; }
th { background: #f1f6e6; font-weight: 500; text-align: left; }
th, td { border-bottom: 0.5px solid #cdd7b8; padding: 0.28rem 0.45rem; vertical-align: top; }
.tcap { font-size: 0.86rem; margin: 1.1rem 0 0.25rem; }
.front .band { position: absolute; top: 0; left: 0; width: 595px; height: 14px; background: #84b819; }
.front .uni { font-size: 0.92rem; line-height: 1.45; color: #555; margin-top: 0.4rem; }
.front h1.title { font-size: 2.45rem; line-height: 1.12; border: 0; padding: 0; margin: 11rem 0 0; }
.front .subtitle { font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; font-size: 1.45rem; color: #4d6f12; margin: 0.45rem 0 0; }
.front .rule { width: 3.6rem; height: 3px; background: #84b819; margin: 1.4rem 0 1.1rem; }
.front .course { font-size: 1.12rem; line-height: 1.55; margin-bottom: 0.9rem; }
.front table.staff { width: auto; font-size: 0.95rem; margin: 0; }
.front table.staff td { border: 0; padding: 0.12rem 1.4rem 0.12rem 0; }
.front table.staff td:first-child { color: #666; }
.front table.team { width: 75%; font-size: 0.95rem; margin-top: 7rem; }
.front table.team.wide { width: 100%; }
.front .repo { font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; font-size: 0.92rem; color: #555; margin-top: 1.3rem; }
.toc h1 { border: 0; padding: 0; }
.toc h2.lof { font-size: 1.22rem; margin: 1.6rem 0 0.4rem; }
.toc .lf { font-size: 0.95rem; }
.toc .lf .tnum { min-width: 5.4rem; }
ul.refs { list-style: none; padding-left: 0; }
ul.refs li { padding-left: 1.6em; text-indent: -1.6em; margin: 0 0 0.6rem; }
.toc .entry { display: flex; align-items: baseline; margin: 0.25rem 0; }
.toc .entry a { color: #1d1d1d; display: flex; align-items: baseline; }
.toc .l1 { font-weight: 500; margin-top: 0.8rem; }
.toc .l2 { margin-left: 2.1rem; font-size: 0.95rem; }
.toc .tnum { color: #4d6f12; display: inline-block; min-width: 2.1rem; flex: none; padding-right: 0.25rem; }
.toc .pg { margin-left: auto; padding-left: 0.4rem; }
.toc .fill { flex: 1; border-bottom: 1px dotted #9a9a96; margin: 0 0.45rem; position: relative; top: -0.28rem; }
.nbnote { font-size: 0.9rem; color: #555; }
.prompt { font-size: 0.7rem; color: #4d6f12; margin: 0.8rem 0 0.15rem; }
pre { font-family: Menlo, Consolas, "DejaVu Sans Mono", monospace; font-size: 0.72rem; line-height: 1.38; white-space: pre-wrap; word-wrap: break-word; margin: 0; }
pre.code { background: #f6f8f1; border-left: 2px solid #84b819; padding: 0.45rem 0.6rem; }
pre.code .c { color: #6f7d5c; font-style: italic; }
pre.out { border-left: 2px solid #d8d8d4; padding: 0.3rem 0.6rem; margin: 0.35rem 0 0.6rem; color: #333; }
.out-img { text-align: center; margin: 0.5rem 0 0.9rem; }
.out-img img { max-width: 100%; max-height: 300px; }
.out-html { margin: 0.4rem 0 0.8rem; }
.out-html table { font-size: 0.62rem; margin: 0; border: 0; }
.out-html th, .out-html td { padding: 0.18rem 0.22rem; text-align: right; border: 0; border-bottom: 0.5px solid #cdd7b8; }
.out-html tbody th { background: none; }
.spacer { margin: 0; padding: 0; }
.pnum { position: absolute; left: 0; width: 595px; text-align: center; font-size: 9px; color: #6b6b6b; }
"""

# Chrome and Edge make the pages themselves when they print: A4, each part on a new page, numbers from page 2 on.
# Page numbers in the margin need Chrome or Edge 131 or newer. The contents lines stay links, without page numbers.
PRINT_CSS = """
@page { size: A4; margin: 64pt 72pt 72pt; }
@page { @bottom-center { content: counter(page); font-family: Charter, Georgia, serif; font-size: 9pt; color: #6b6b6b; } }
@page :first { @bottom-center { content: none; } }
body { width: auto; padding: 0; }
section.toc, section.part, h3.newpage { break-before: page; }
h1, h2, h3, .tcap, .prompt { break-after: avoid; }
figure, .out-img, tr, .toc .entry, ul.refs li, blockquote { break-inside: avoid; }
.front .band, .toc .fill, .toc .pg { display: none; }
"""

HEADING = re.compile(r"^(#{1,6})\s+(.*?)(?:\s+#+)?\s*$")
PART_HEADING = re.compile(r"^Part\s+([A-E])\b\s*[–—:.-]*\s*(.*)$", re.I)  # "Part B – Diagnosing the bias"
SECTION_LABEL = re.compile(r"^(?:[Tt]ask\s+)?([A-E]\d+[a-z]?)\b\s*[–—:.)-]*\s*(.*)$")  # "B1 – The data", "D1a: ..."
RULE = re.compile(r"^\s*(?:-{3,}|\*{3,}|_{3,})\s*$")
IMAGE = re.compile(r"^!\[([^\]]*)\]\(([^)]+)\)$")
LIST_ITEM = re.compile(r"^(\s*)(?:[-*+]|\d+\.)\s+(.*)")
BLOCK_START = re.compile(r"^(?:#{1,6}\s|!\[|\s*\||\s*>|\s*(?:[-*+]|\d+\.)\s+|\s*(?:-{3,}|\*{3,}|_{3,})\s*$)")
REFS_HEADING = re.compile(r"^#{1,3}\s*(?:references|reference list|sources|bibliography|literature)\s*:?\s*$", re.I | re.M)
REF_ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+(.*)")


def read_text(path):
    """A text file as UTF-8 with \\n line ends, also when it was saved on Windows (BOM, CRLF)."""
    return path.read_text(encoding="utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")


def inline(text):
    """Inline markdown: code spans, bold, italics, links and bare URLs."""
    codes = []

    def keep(m):
        codes.append(m.group(1))
        return f"\x00{len(codes) - 1}\x00"

    t = html.escape(re.sub(r"`([^`]+)`", keep, text), quote=False)
    t = re.sub(r'"([^"<>]+)"', "“\\1”", t)  # typographic quotes and apostrophes (code spans are kept as they are)
    t = re.sub(r"(\w)'(\w)", "\\1’\\2", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r'(?<![">])(https?://[^\s<]+?)(?=[.,;)]?(?:\s|$))', r'<a href="\1">\1</a>', t)
    return re.sub("\x00(\\d+)\x00", lambda m: f"<code>{html.escape(codes[int(m.group(1))], quote=False)}</code>", t)


def render_list(items, ordered):
    """items = [indent, text] pairs; deeper indents become nested lists."""
    root = {"children": []}
    stack = [(-1, root)]
    for indent, text in items:
        while stack[-1][0] >= indent:
            stack.pop()
        node = {"text": text, "children": []}
        stack[-1][1]["children"].append(node)
        stack.append((indent, node))
    tag = "ol" if ordered else "ul"

    def emit(nodes):
        return f"<{tag}>" + "".join(
            f"<li>{inline(n['text'])}{emit(n['children']) if n['children'] else ''}</li>" for n in nodes) + f"</{tag}>"

    return emit(root["children"])


def section_heading(text, part):
    """A "## B1 – Title" heading: numbered with its task label and listed in the contents."""
    part["sections"] += 1
    hid = f"s{part['letter']}-{part['sections']}"
    m = SECTION_LABEL.match(text)
    label, title = (m.group(1), m.group(2)) if m and m.group(2) else ("", text)
    number = f'<span class="num">{label}</span> ' if label else ""
    toc.append((2, label, title, hid))
    return f'<h2 id="{hid}">{number}{inline(title)}</h2>'


def md_blocks(md, part=None):
    """Markdown -> HTML. In a part (part = {"letter": "B", "sections": 0}), "#" and "##" headings become numbered
    sections in the contents, except the "# Part B – Title" line, which part_html writes once.
    In the notebook (part = None) every heading becomes a plain h3."""
    lines, out, i = md.split("\n"), [], 0
    n = len(lines)
    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        m = HEADING.match(line)
        if m:
            level, text = len(m.group(1)), m.group(2).strip()
            i += 1
            if part is None:
                # in the notebook, "# Part B - ..." starts a new page, like the parts of the report
                newpage = ' class="newpage"' if level == 1 and PART_HEADING.match(text) else ""
                out.append(f"<h3{newpage}>{inline(text)}</h3>")
            elif level >= 3:
                out.append(f"<h3>{inline(text)}</h3>")
            elif not (level == 1 and PART_HEADING.match(text)):
                out.append(section_heading(text, part))
            continue
        if line.lstrip().startswith(">"):  # a quote, such as the letter in D1c: without the ">" it is Markdown again
            quoted = []
            while i < n and lines[i].lstrip().startswith(">"):
                quoted.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            out.append(f"<blockquote>{md_blocks(chr(10).join(quoted), part)}</blockquote>")
            continue
        if RULE.match(line):
            out.append("<hr>")
            i += 1
            continue
        m = IMAGE.match(line.strip())
        if m:  # image, with the following "**Figure ..." paragraph as its caption
            i += 1
            while i < n and not lines[i].strip():
                i += 1
            cap = []
            if i < n and lines[i].startswith("**Figure"):
                while i < n and lines[i].strip():
                    cap.append(lines[i].strip())
                    i += 1
            caption = f"<figcaption>{inline(' '.join(cap))}</figcaption>" if cap else ""
            fid = "fig-" + re.sub(r"[^\w-]", "_", m.group(2).rsplit("/", 1)[-1].rsplit(".", 1)[0])
            label, _, title = m.group(1).partition(" – ")
            if part is not None and label.startswith("Figure"):
                figures.append((label, title or label, fid))
            out.append(f'<figure id="{fid}" class="{fid}"><img src="{html.escape(m.group(2))}" alt="{html.escape(m.group(1))}">'
                       f"{caption}</figure>")
            continue
        if line.lstrip().startswith("|"):
            rows = []
            while i < n and lines[i].lstrip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head, body = rows[0], rows[2:]
            out.append("<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
                       + "</tbody></table>")
            continue
        m = LIST_ITEM.match(line)
        if m:
            ordered, items = line.strip()[0] not in "-*+", []
            while (i < n and lines[i].strip() and not HEADING.match(lines[i])
                   and not lines[i].lstrip().startswith(("|", ">"))):
                mm = LIST_ITEM.match(lines[i])
                if mm:
                    items.append([len(mm.group(1)), mm.group(2)])
                else:
                    items[-1][1] += " " + lines[i].strip()  # a list item that runs over several lines
                i += 1
            out.append(render_list(items, ordered))
            continue
        para = [line.strip()]  # the first line always belongs to the paragraph
        i += 1
        while i < n and lines[i].strip() and not BLOCK_START.match(lines[i]):
            para.append(lines[i].strip())
            i += 1
        text = " ".join(para)
        nxt = i
        while nxt < n and not lines[nxt].strip():
            nxt += 1
        is_table_caption = text.startswith("**Table") and nxt < n and lines[nxt].lstrip().startswith("|")
        out.append(f'<p class="tcap">{inline(text)}</p>' if is_table_caption else f"<p>{inline(text)}</p>")
    return "\n".join(out)


def split_refs(text):
    """Cut off the "## References" section; its entries go into the one merged reference list."""
    m = REFS_HEADING.search(text)
    if not m:
        return text
    body, tail = text[:m.start()], text[m.end():]
    later = re.search(r"^#{1,6}\s", tail, re.M)  # text after the list, under a new heading, stays in the part
    if later:
        body += "\n" + tail[later.start():]
        tail = tail[:later.start()]
    entry = []

    def close():
        if entry:
            refs.append(" ".join(entry))
            entry.clear()

    for line in tail.split("\n"):
        item = REF_ITEM.match(line)
        if item:
            close()
            entry.append(item.group(1).strip())
        elif line.strip():
            entry.append(line.strip())  # an entry that runs over several lines
        else:
            close()
    close()
    return body


def split_comment(line):
    quote = None
    for k, ch in enumerate(line):
        if quote:
            if ch == quote:
                quote = None
        elif ch in "'\"":
            quote = ch
        elif ch == "#":
            return line[:k], line[k:]
    return line, ""


def code_html(src):
    rows = []
    for line in src.split("\n"):
        code, comment = split_comment(line)
        rows.append(html.escape(code, quote=False)
                    + (f'<span class="c">{html.escape(comment, quote=False)}</span>' if comment else ""))
    return "\n".join(rows)


def joined(v):
    return "".join(v) if isinstance(v, list) else v


def notebook_html(path):
    """Every cell part (prompt, code, output) is its own top-level block, so the paginator can place each one.
    Returns the HTML and the number of cells."""
    nb = json.loads(path.read_text(encoding="utf-8"))
    out = []
    for c in nb["cells"]:
        src = joined(c["source"]).replace("\r\n", "\n")
        if c["cell_type"] == "markdown":
            out.append(md_blocks(src))
            continue
        if c["cell_type"] != "code" or not (src.strip() or c.get("outputs")):
            continue
        count = c.get("execution_count")
        out.append(f'<div class="prompt">In [{count if count else "&nbsp;"}]</div>')
        out.append(f'<pre class="code">{code_html(src)}</pre>')
        stdout = []  # consecutive prints are shown as one block

        def flush():
            if stdout:
                out.append(f'<pre class="out">{html.escape("".join(stdout).strip(chr(10)), quote=False)}</pre>')
                stdout.clear()

        for o in c.get("outputs", []):
            kind = o["output_type"]
            if kind == "stream":
                if o.get("name") != "stderr":  # library warnings are left out
                    stdout.append(joined(o["text"]))
                continue
            flush()
            if kind in ("execute_result", "display_data"):
                data = o["data"]
                if "image/png" in data:
                    png = joined(data["image/png"]).strip()
                    out.append(f'<div class="out-img"><img src="data:image/png;base64,{png}"></div>')
                elif "text/html" in data:
                    out.append(f'<div class="out-html">{joined(data["text/html"])}</div>')
                elif "text/plain" in data:
                    out.append(f'<pre class="out">{html.escape(joined(data["text/plain"]), quote=False)}</pre>')
            elif kind == "error":
                out.append(f'<pre class="out">{html.escape(o["ename"] + ": " + o["evalue"], quote=False)}</pre>')
        flush()
    return "\n".join(out), len(nb["cells"])


def front(team):
    # members: [name, matriculation number, email]; a column is shown only if it is filled in for everyone
    members = [([str(v) for v in m] + ["", ""])[:3] for m in team["members"]]
    show_number, show_email = all(m[1] for m in members), all(m[2] for m in members)
    head = ("<th>Name</th>" if show_number or show_email else "<th>Team</th>") \
        + ("<th>Matriculation number</th>" if show_number else "") + ("<th>Email</th>" if show_email else "")
    rows = "".join(
        f"<tr><td>{html.escape(name)}</td>"
        + (f"<td>{html.escape(number)}</td>" if show_number else "")
        + (f'<td><a href="mailto:{html.escape(email)}">{html.escape(email)}</a></td>' if show_email else "")
        + "</tr>" for name, number, email in members)
    team_class = "team wide" if show_email else "team"
    repo = team.get("repo", "")
    shown_repo = repo[len("https://"):] if repo.startswith("https://") else repo
    repo_line = f'<p class="repo">Repository: <a href="{html.escape(repo)}">{html.escape(shown_repo)}</a></p>' if repo else ""
    title, subtitle = html.escape(team["title"]), html.escape(team["subtitle"])
    course, term = html.escape(team["course"]), html.escape(team["term"])
    lecturer, instructor = html.escape(team["lecturer"]), html.escape(team["instructor"])
    return f"""<section class="front">
<div class="band"></div>
<p class="uni">TU Dortmund University<br>Department of Computer Science · Chair of Enterprise Computing</p>
<h1 class="title">{title}</h1>
<p class="subtitle">{subtitle}</p>
<div class="rule"></div>
<p class="course">{course}<br>{term}</p>
<table class="staff"><tr><td>Lecturer</td><td>{lecturer}</td></tr>
<tr><td>Exercise instructor</td><td>{instructor}</td></tr></table>
<table class="{team_class}"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>
{repo_line}
</section>"""


def contents():
    def entry(cls, num, title, target):
        # number and title in their own boxes, so a long title wraps under itself (the space keeps bookmarks readable)
        return (f'<div class="entry {cls}"><a href="#{target}"><span class="tnum">{html.escape(num)}</span> '
                f'<span class="ttl">{inline(title)}</span></a><span class="fill"></span><span class="pg"></span></div>')

    rows = "".join(entry(f"l{level}", num, title, hid) for level, num, title, hid in toc)
    figs = "".join(entry("lf", label, title, fid) for label, title, fid in figures)
    lof = f'<h2 class="lof">List of figures</h2>{figs}' if figures else ""
    return f'<section class="toc"><h1>Contents</h1>{rows}{lof}</section>'


def part_title(texts, letter, default):
    """The title from the part's "# Part X – Title" line, or the default one."""
    for text in texts:
        for line in text.split("\n"):
            m = HEADING.match(line)
            p = PART_HEADING.match(m.group(2).strip()) if m and len(m.group(1)) == 1 else None
            if p and p.group(1).upper() == letter and p.group(2).strip():
                return p.group(2).strip()
    return default


def part_html(letter, default, texts):
    """One part: its heading, then the texts of its files in order."""
    title, hid = part_title(texts, letter, default), "part" + letter
    toc.append((1, letter, title, hid))
    state = {"letter": letter, "sections": 0}
    body = "\n".join(md_blocks(text, state) for text in texts)
    return f'<section class="part"><h1 id="{hid}"><span class="num">{letter}</span> {inline(title)}</h1>\n{body}</section>'


def page_css(engine):
    if engine == "webkit":
        return CSS
    # Chrome and Edge print 1 CSS px as 0.75 pt, so every length becomes pt, the size it has on the WebKit path
    return re.sub(r"(\d*\.?\d+)px\b", r"\1pt", CSS) + PRINT_CSS


def build(snap, team, notebook=None, notebook_name="", engine="webkit"):
    """Write <snap>/report/case3_report.html, next to the copied report files, so the image paths keep working.
    Returns its path and a summary of what went in."""
    del toc[:], figures[:], refs[:]
    report = snap / "report"
    sections, included, missing = [], [], []
    for letter, files, default in PARTS:
        texts = []
        for name in files:
            if (report / name).is_file():
                texts.append(split_refs(read_text(report / name)))
            else:
                missing.append("report/" + name)
        if texts:
            sections.append(part_html(letter, default, texts))
            included.append(letter)
    # APA order: by the authors' names, ignoring punctuation, so "Barocas, Hardt" comes before "Barocas & Selbst"
    unique_refs = sorted(set(" ".join(r.split()) for r in refs),
                         key=lambda r: " ".join(re.sub(r"[^\w\s]", " ", r.lower()).split()))
    if unique_refs:
        toc.append((1, "", "References", "refs"))
        items = "".join(f"<li>{inline(r)}</li>" for r in unique_refs)
        sections.append(f'<section class="part"><h1 id="refs">References</h1><ul class="refs">{items}</ul></section>')
    cells = 0
    if notebook:
        cells_html, cells = notebook_html(notebook)
        toc.append((1, "", "Appendix: Jupyter notebook", "appendix"))
        sections.append(f"""<section class="part"><h1 id="appendix">Appendix: Jupyter notebook</h1>
<p class="nbnote">Our completed copy of the course notebook, <code>{html.escape(notebook_name)}</code>, with the outputs as saved.
Warnings printed by libraries are left out.</p>
{cells_html}
</section>""")

    title = html.escape(team["title"] + " – " + team["subtitle"])
    author = html.escape(", ".join(str(m[0]) for m in team["members"]))
    subject = html.escape(team["course"] + ", " + team["term"])
    body = "\n".join(sections)
    page = report / "case3_report.html"
    page.write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{title}</title>
<meta name="author" content="{author}">
<meta name="subject" content="{subject}"><style>{page_css(engine)}</style></head>
<body>
{front(team)}
{contents()}
{body}
</body></html>""", encoding="utf-8")
    summary = {"parts": included, "missing": missing, "sections": sum(1 for t in toc if t[0] == 2),
               "references": len(unique_refs), "figures": len(figures), "notebook_cells": cells}
    return page, summary
