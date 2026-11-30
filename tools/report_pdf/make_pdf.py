"""Build the Case 3 report as one PDF from this repo, on macOS, Windows or Linux.

    python tools/report_pdf/make_pdf.py --team ../team.json --out ../case3_report.pdf

Needs Python 3.8 or newer and nothing to install. The pages are laid out by WebKit on macOS,
and by Chrome or Edge on Windows and Linux. README.md in this folder explains the steps."""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.dont_write_bytecode = True  # no __pycache__ folder in the repo
sys.path.insert(0, str(HERE))
import build  # noqa: E402  (build.py, next to this file)

FRONT_PAGE_KEYS = ["title", "subtitle", "members", "course", "term", "lecturer", "instructor"]


def stop(message):
    sys.exit("\nStopped: " + message)


def find_browser():
    """The first Chrome, Edge or Chromium in the usual places."""
    places = []
    if sys.platform == "win32":
        for var in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
            base = os.environ.get(var)
            if base:
                places += [Path(base, "Google", "Chrome", "Application", "chrome.exe"),
                           Path(base, "Microsoft", "Edge", "Application", "msedge.exe")]
    elif sys.platform == "darwin":
        places += [Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
                   Path("/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"),
                   Path("/Applications/Chromium.app/Contents/MacOS/Chromium")]
    for place in places:
        if place.is_file():
            return str(place)
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
                 "microsoft-edge", "microsoft-edge-stable", "chrome", "msedge"):
        found = shutil.which(name)
        if found:
            return found
    return None


def run(command, timeout=300):
    try:
        return subprocess.run(command, capture_output=True, encoding="utf-8", errors="replace", timeout=timeout)
    except subprocess.TimeoutExpired:
        stop(f"{Path(command[0]).name} did not finish within {timeout // 60} minutes.")


def render_webkit(page, pdf):
    """macOS: WebKit lays out the page, paginate.js splits it into A4 pages, and render.js writes vector PDF
    with links and bookmarks. Returns the number of pages and any heading left alone at the bottom of a page."""
    result = run(["osascript", "-l", "JavaScript", str(HERE / "render.js"), str(page), str(HERE / "paginate.js"), str(pdf)])
    if result.returncode != 0 or not pdf.is_file():
        stop("WebKit could not lay out the report:\n" + result.stderr.strip())
    try:
        info = json.loads(result.stdout)
    except ValueError:
        return None, []
    return info.get("pages"), info.get("orphans", [])


def render_browser(page, pdf, browser, work):
    """Windows and Linux: Chrome or Edge prints the page to PDF, without opening a window.
    The print rules in the page make the A4 pages."""
    result = run([browser, "--headless", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
                  "--user-data-dir=" + str(work / "browser-profile"),  # its own profile, so an open browser doesn't interfere
                  "--no-pdf-header-footer", "--print-to-pdf-no-header",  # no date, title or address in the margins
                  "--generate-pdf-document-outline",  # bookmarks, in browser versions that support it
                  "--print-to-pdf=" + str(pdf), page.as_uri()])
    if not pdf.is_file() or pdf.stat().st_size == 0:
        stop("the browser wrote no PDF:\n" + (result.stderr or result.stdout).strip()[-2000:])


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")  # paths with characters the Windows console can't show
    parser = argparse.ArgumentParser(description="Build the Case 3 report PDF from this repo.")
    parser.add_argument("--out", required=True,
                        help="where to save the PDF, outside this repo (for example ../case3_report.pdf)")
    parser.add_argument("--notebook",
                        help="a notebook to add as an appendix (optional; Case 3 has none)")
    parser.add_argument("--team", default=str(HERE / "team.json"),
                        help="the front page (default: team.json in this folder; see team.example.json)")
    parser.add_argument("--engine", choices=["auto", "webkit", "browser"], default="auto",
                        help="webkit (macOS) or browser (Chrome or Edge); auto takes webkit on macOS")
    parser.add_argument("--browser", help="path to Chrome, Edge or Chromium, if it isn't found by itself")
    args = parser.parse_args()

    # the front page
    team_path = Path(args.team).expanduser().resolve()
    if not team_path.is_file():
        stop(f"no front-page file at {team_path}.\n"
             f"Copy team.example.json to team.json in {HERE} and fill in the matriculation numbers.")
    try:
        team = json.loads(team_path.read_text(encoding="utf-8-sig"))
    except ValueError as e:
        stop(f"{team_path} is not valid JSON: {e}")
    lacking = [key for key in FRONT_PAGE_KEYS if not team.get(key)]
    if lacking:
        stop(f"{team_path} has no {', '.join(lacking)} (see team.example.json).")
    warnings = []
    if any(len(m) < 2 or not str(m[1]).strip("0 ") for m in team["members"]):
        warnings.append("A matriculation number in team.json is missing or still 000000.")

    # the notebook and the output
    notebook = Path(args.notebook).expanduser().resolve() if args.notebook else None
    if notebook and not notebook.is_file():
        stop(f"no notebook at {notebook}.")
    out = Path(args.out).expanduser().resolve()
    if out.is_dir():
        out = out / "case3_report.pdf"
    if out == REPO or REPO in out.parents:
        stop("save the PDF outside this repo. It holds our matriculation numbers, and the repo is public.\n"
             "For example: --out ../case3_report.pdf")
    if not out.parent.is_dir():
        stop(f"the folder {out.parent} does not exist.")

    # the layout engine
    engine = args.engine
    if engine == "auto":
        engine = "webkit" if sys.platform == "darwin" else "browser"
    if engine == "webkit" and sys.platform != "darwin":
        stop("the webkit engine needs macOS. Use --engine browser.")
    browser = None
    if engine == "browser":
        browser = (shutil.which(args.browser) or args.browser) if args.browser else find_browser()
        if not browser or not Path(browser).is_file():
            stop("Chrome or Edge was not found. Install Google Chrome, or give the browser's path with --browser.")

    # build in a temporary folder, so nothing generated ends up in the repo
    work = Path(tempfile.mkdtemp(prefix="case3_report_"))
    try:
        (work / "report").mkdir()
        if (REPO / "report" / "img").is_dir():
            shutil.copytree(REPO / "report" / "img", work / "report" / "img")
        for name in build.FILES:
            if (REPO / "report" / name).is_file():
                shutil.copy2(REPO / "report" / name, work / "report" / name)
        copy = None
        if notebook:
            copy = work / "notebook.ipynb"
            shutil.copy2(notebook, copy)
        page, summary = build.build(work, team, copy, notebook.name if notebook else "", engine)
        pdf = work / "report.pdf"
        if engine == "webkit":
            pages, orphans = render_webkit(page, pdf)
        else:
            render_browser(page, pdf, browser, work)
            pages, orphans = None, []  # the browser makes the pages itself and keeps headings with their text
        try:
            shutil.copyfile(pdf, out)
        except OSError as e:
            stop(f"could not save {out} ({e}). If the PDF is open in a viewer, close it and run this again.")
    finally:
        shutil.rmtree(work, ignore_errors=True)

    # what went in
    for name in summary["missing"]:
        warnings.append(f"{name} is missing, so it is not in the PDF.")
    for o in orphans:
        warnings.append(f"\"{o['text']}\" is alone at the bottom of page {o['page']}.")
    print("Parts:      " + (", ".join(summary["parts"]) or "none"))
    print(f"Sections:   {summary['sections']}, references: {summary['references']}, figures: {summary['figures']}")
    print("Appendix:   " + (f"{notebook.name} ({summary['notebook_cells']} cells)" if notebook else "none"))
    print("Layout:     " + ("WebKit (macOS)" if engine == "webkit" else browser))
    print(f"Saved:      {out}" + (f" ({pages} pages)" if pages else ""))
    for w in warnings:
        print("Warning:    " + w)


if __name__ == "__main__":
    main()
