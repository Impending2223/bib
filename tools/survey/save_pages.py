"""Pages of a site opened one after another in a Chrome window and saved whole (.mht), for the owner to run.

The owner, Dec. 30, 2026: a script that runs a real browser, the owner at it to answer the site's checks. Run by the
owner on their own computer; no session of ours runs it.

    pip install playwright                      (once; it drives the Chrome already installed)
    python save_pages.py FOLDER                 the pages of renmin-ribao-pages.txt, beside this file, into FOLDER
    python save_pages.py FOLDER --list FILE     another list: one address a line

STYLE
1. It opens a visible Chrome window with a profile of its own, and changes nothing about how Chrome presents itself.
2. A page is saved once its text is there. Where the site asks for a check, the script stops and waits for the person
   at the window to answer it (ten minutes); it does not answer checks. Unanswered, or the site refusing (429), it ends.
3. A page already in FOLDER is not opened again, whether saved by hand (Chrome's own name, "人民日报 1963-10-04 第2版...")
   or by this script: run it again to go on. Files are named "人民日报 1963-10-04 第2版.mht", as Chrome names them.
4. One page at a time, some seconds apart (--wait).
"""
import argparse
import os
import random
import re
import sys
import time

PAPERS = {"renminribao": "人民日报", "cankaoxiaoxi": "参考消息"}
ADDRESS = re.compile(r"/(renminribao|cankaoxiaoxi)/(\d{4})/(\d\d)/(\d\d)/(\d+)/?$")
SAVED = re.compile(r"(人民日报|参考消息)\s*(\d{4}-\d\d-\d\d)\s*第\s*(\d+)\s*版")
READY = ("本页目录", "返回当日全部版面")      # on every page of the paper; on no check


def key(url):
    m = ADDRESS.search(url)
    return m and (PAPERS[m[1]], f"{m[2]}-{m[3]}-{m[4]}", int(m[5]))


def saved(folder):
    """{(paper, date, page)} of the files in the folder."""
    return {(m[1], m[2], int(m[3])) for m in map(SAVED.search, os.listdir(folder)) if m}


def text_is_there(page):
    try:
        t = page.evaluate("document.body ? document.body.innerText : ''")
    except Exception:                        # the page is changing under us (a check just passed)
        return False
    return any(x in t for x in READY)


def wait_for(page, seconds):
    """True once the paper's text is on the page; after 15 seconds without it, the person is asked to look."""
    start, asked = time.time(), False
    while time.time() - start < seconds:
        if text_is_there(page):
            return True
        if not asked and time.time() - start > 15:
            print("   Look at the Chrome window: if it shows a check, answer it. The script waits.", flush=True)
            asked = True
        time.sleep(1)
    return False


def main(argv=None):
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("folder")
    ap.add_argument("--list", default=os.path.join(here, "renmin-ribao-pages.txt"))
    ap.add_argument("--wait", type=float, default=8, help="seconds between pages")
    ap.add_argument("--patience", type=float, default=600, help="seconds to wait for a check to be answered")
    ap.add_argument("--browser", help="the browser's program, if Chrome is not found")
    a = ap.parse_args(argv)
    os.makedirs(a.folder, exist_ok=True)
    with open(a.list, encoding="utf-8") as fh:
        urls = [x.strip() for x in fh if x.strip() and not x.startswith("#")]
    have = saved(a.folder)
    left = [u for u in urls if key(u) and key(u) not in have]
    print(f"{len(urls)} pages on the list; {len(left)} to save.")
    if not left:
        return 0
    from playwright.sync_api import sync_playwright
    absent = []
    with sync_playwright() as p:
        kw = {"executable_path": a.browser} if a.browser else {"channel": "chrome"}
        ctx = p.chromium.launch_persistent_context(os.path.join(os.path.expanduser("~"), ".save-pages-chrome"),
                                                   headless=False, no_viewport=True, **kw)
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        done = 0
        try:
            for n, u in enumerate(left, start=1):
                paper, date, no = key(u)
                print(f"{n} of {len(left)}: {paper} {date}, p. {no}", flush=True)
                r = page.goto(u, wait_until="domcontentloaded", timeout=90000)
                if r and r.status == 404:
                    print("   not on the site")
                    absent.append(u)
                    continue
                if r and r.status == 429:
                    print("The site says there are too many requests. Stopped: try again another day.")
                    return 1
                if not wait_for(page, a.patience):
                    print("The page's text did not come. Stopped: what is saved stays; run it again to go on.")
                    return 1
                mht = ctx.new_cdp_session(page).send("Page.captureSnapshot", {"format": "mhtml"})["data"]
                f = os.path.join(a.folder, f"{paper} {date} 第{no}版.mht")
                with open(f + ".part", "w", encoding="utf-8", newline="") as fh:
                    fh.write(mht)
                os.replace(f + ".part", f)
                done += 1
                if n < len(left):
                    time.sleep(a.wait + random.random() * a.wait / 2)
        finally:
            print(f"{done} saved in {a.folder}." + (f" Not on the site: {len(absent)}: " + " ".join(absent) if absent else ""))
            ctx.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
