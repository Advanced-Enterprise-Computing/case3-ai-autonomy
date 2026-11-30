# Report PDF

Builds our report as one PDF, ready to upload:

- a front page with the team, and a contents page where every line is a link
- Part A from `report/part_a.md`, `report/part_a1.md` and `report/part_a2.md`, in that order
- Part B from `report/part_b.md`
- one reference list, merged from all parts

Anyone in the team can run it, on macOS, Windows or Linux. A file that isn't written yet is skipped, so the script also works before everything is in.

## What you need

- **Python 3.8 or newer.** Nothing to install.
- **On Windows and Linux: Google Chrome or Microsoft Edge.** Every Windows PC has Edge.
- **`team.json` for the front page.** Copy `team.example.json` in this folder to `team.json`, and replace each `000000` with that person's matriculation number. Git ignores `team.json`, so the numbers stay on your computer.

## Build it

Run `git pull` first, so you have everyone's latest texts. Then, in the repo folder:

**Windows** (PowerShell or Command Prompt)

```
py tools\report_pdf\make_pdf.py --out ..\case3_report.pdf
```

**macOS and Linux**

```bash
python3 tools/report_pdf/make_pdf.py --out ../case3_report.pdf
```

`../case3_report.pdf` saves the PDF next to the repo folder. It must stay outside the repo, because it holds our matriculation numbers and this repo is public. The script refuses a path inside the repo, and git ignores PDF files.

At the end, the script lists the parts, sections and references that went in, and where the PDF is. Then it warns about anything missing, such as a file that isn't written yet or a matriculation number that is still `000000`.

## Options

| Option | Use |
|---|---|
| `--team PATH` | a `team.json` kept somewhere else (default: the one in this folder) |
| `--engine browser` | lay out with Chrome or Edge on a Mac too |
| `--browser PATH` | the browser to use, if it isn't found by itself |

## macOS and Windows

Both give A4 pages with the same text and style, and every part starts on a new page.

| | macOS | Windows and Linux |
|---|---|---|
| Lays out the pages | WebKit, part of macOS | Chrome or Edge, without opening a window |
| Page numbers | yes | yes, with Chrome or Edge 131 or newer |
| Contents | links with page numbers | links without page numbers |
| Bookmarks | yes | depends on the browser version |

## Writing a part so it shows up right

- **Files:** Part A is three files, joined in this order: `part_a.md` (the title and the intro), `part_a1.md` (A1a–A1d), `part_a2.md` (A1e–A1g). Part B is `part_b.md`.
- **Headings:** `# Part B – Title` once at the top of a part, and `## B1 – Title` for each task. Labels such as `A1a` become the section numbers. Both levels go into the contents.
- **References:** a `## References` heading at the end of the file, with one `- ` line per source. All lists are merged into one, sorted and without duplicates.
- **Quotes:** lines that start with `> ` become one framed block.
- **Figures:** a line `![Figure B1 – Title](img/file.png)`, with the image in `report/img/`, and below it a paragraph that starts with `**Figure B1.**` as the caption. Figures go into a list of figures after the contents.

## How it works

1. `make_pdf.py` copies the texts and the figures into a temporary folder, so nothing generated ends up in the repo.
2. `build.py` turns them into one HTML page: the front page, the contents, the parts and the references.
3. The page is laid out as A4:
   - **macOS:** `render.js` loads it in WebKit, and `paginate.js` splits it into pages.
     - Every part starts on a new page.
     - Paragraphs, lists and tables can break between lines or rows. At least two lines stay on each side, and a split table repeats its header row.
     - Headings stay with their text. Two headings in a row move to the next page together.
     - The script warns if a heading still ends up alone at the bottom of a page.
     - Then `render.js` writes vector PDF with links and bookmarks.
   - **Windows and Linux:** the browser prints the page to PDF. Print rules in the page start each part on a new page and keep headings with their text.

## If it stops

- **No front-page file:** create `team.json` as described above, or pass `--team`.
- **Chrome or Edge not found:** give the path, for example `--browser "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"`.
- **The PDF can't be saved (Windows):** close it in your PDF viewer, then run the script again.
