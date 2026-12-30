"""The whole series held in memory by one process, so that a question of it is answered at once and not after the load
(about half a minute). For a session's own use while it works; it writes nothing.

    python3 tools/held.py serve SOCKET &         hold it (stop it, by its process id, before a build: it takes the memory)
    python3 tools/held.py show SOCKET ID ...     each entry as its page draws it, footnotes and all, in plain text
    python3 tools/held.py run SOCKET FILE.py     run the file with the series in it as `S`, and print what it prints

STYLE
1. SOCKET is a path in the session's scratchpad. Only programs of this machine's user can reach it.
2. Each question is answered by a fork, so nothing a file does to `S` is there for the next. A module of tools/bib changed
   since the start is loaded again in the fork; an entry changed on the disk is not: stop it and serve again.
3. `show` reads the built form without a build: use it for the look of an entry after a change to footnotes.py.
"""
import contextlib
import html
import importlib
import io
import json
import os
import re
import signal
import socket
import sys
import traceback

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def text(h):
    h = re.sub(r"<sup[^>]*>(.*?)</sup>", r"^\1", h)
    h = re.sub(r"<a [^>]*>(.*?)</a>", r"‹\1›", h).replace("</span>", " ")
    h = re.sub(r"<i[^>]*>|</i>", "*", h)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip()


def times():
    return {m: os.path.getmtime(x.__file__) for m, x in list(sys.modules.items())
            if m.startswith("bib") and getattr(x, "__file__", None)}


def answer(T, req):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        if req.get("code"):
            exec(compile(req["code"], "FILE", "exec"), {"S": T.series, "T": T, "__name__": "held"})
        for i in req.get("ids", []):
            hit = T.series.get(i)
            print(f"## {i}\n{text(T.html(hit[2])) if hit else 'no such entry'}\n")
    return out.getvalue()


def serve(path):
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    os.chdir(ROOT)
    from bib import patchpages
    T = patchpages.Today(lambda s: None)
    T.series
    base = times()
    if os.path.exists(path):
        os.unlink(path)
    s = socket.socket(socket.AF_UNIX)
    s.bind(path)
    os.chmod(path, 0o600)
    s.listen(8)
    signal.signal(signal.SIGCHLD, signal.SIG_IGN)
    print(f"ready: {os.getpid()}", flush=True)
    while True:
        c, _ = s.accept()
        if os.fork():
            c.close()
            continue
        f = c.makefile("rw")
        try:
            req = json.loads(f.readline())
            for m, t in times().items():
                if t != base.get(m):
                    importlib.reload(sys.modules[m])
            f.write(answer(T, req))
        except Exception:
            f.write(traceback.format_exc())
        f.flush()
        f.close()
        c.close()
        os._exit(0)


def main(a):
    if len(a) < 2 or a[0] not in ("serve", "show", "run"):
        return print(__doc__)
    if a[0] == "serve":
        return serve(a[1])
    s = socket.socket(socket.AF_UNIX)
    s.connect(a[1])
    f = s.makefile("rw")
    f.write(json.dumps({"ids": a[2:]} if a[0] == "show" else {"code": open(a[2], encoding="utf-8").read()}) + "\n")
    f.flush()
    print(f.read())


if __name__ == "__main__":
    main(sys.argv[1:])
