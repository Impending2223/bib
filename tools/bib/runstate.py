"""Runs that survive an interruption (the owner, Dec. 20, 2026): the container restarts without warning and kills every
process, and a full build takes about an hour. What a run has finished is kept on disk against a fingerprint of its
inputs, so that the same command, run again on the same inputs, takes up where the killed one stopped.

    .cache/run/                       git-ignored; this module's alone (notes/guide/layout.md)
        check.json                    the last check that passed: its inputs' fingerprint, the time
        build-<which>.pickle          a build's progress: the fingerprint, the stages finished, what later stages need
        build-<which>/                the calendar's parts held for their contents, the Executive's and Congress's cuts
        prcheck.json                  ./bib prcheck: each step's result on the fingerprint
        lock                          one recording build or prcheck at a time in this tree; holds the holder's pid

STYLE
 1. The fingerprint (fingerprint()): every file git sees under the tree, as it is now: the commit's tree, and each file
    `git status` names (changed, added, deleted, untracked and not ignored) by its bytes; the tree holding the code
    the same way where it is another (BIB_ROOT, the tests' fixture); a tree outside git, by every file's bytes (not
    build/, .cache/, __pycache__). Anything changed means another fingerprint, and the record no longer serves.
 2. The check on record (check_passed, record_check): a check with no errors (and no faults) records its fingerprint.
    `./bib build --resume` and `./bib prcheck` skip the check where one passed on the same inputs; a plain build checks.
 3. A build's stages (Build): build.run marks each stage finished, with the pages it wrote and their sizes, and the
    state later stages read (build.carry). `--resume` restores that state and skips the stages finished on the same
    inputs; a page of a finished stage missing or of another size, or other inputs, and it starts from the beginning.
    A plain full build records its stages too (so that `--resume` can take up a killed one) but never skips one.
 4. One at a time (lock): a recording build or a prcheck holds .cache/run/lock (fcntl, released when the process
    ends however it ends). A second `--resume` or prcheck is refused; a second plain full build runs without recording.
 5. Every record written whole or not at all (a temporary file, then os.replace), so a kill leaves the last one.
"""
import contextlib
import gzip
import hashlib
import json
import os
import pickle
import shutil
import subprocess
import sys
import time

from . import store

FORMAT = 1                                    # the records' form; another number, and old records are not read
CODE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the tree holding tools/bib


def folder():
    return os.path.join(store.ROOT, ".cache", "run")


def now():
    return time.strftime("%Y-%m-%d %H:%M:%S")


def clock():
    return time.strftime("%H:%M:%S")


# ---------------------------------------------------------------- the fingerprint (STYLE 1)

SKIP = {"build", ".cache", ".git", "__pycache__", ".venv", ".hypothesis", ".pytest_cache"}
# Tracked files the build itself rewrites: their changes are its output, not its input, and would otherwise make the
# next run start again from the first step.
BUILD_WRITES = {"notes/proposals/most-cited-unprocured.csv"}


def _git(root, *args):
    return subprocess.run(["git", "--no-optional-locks", "-C", root, *args], capture_output=True, check=True).stdout


def _bytes_of(path):
    h = hashlib.sha1()
    try:
        if os.path.islink(path):
            h.update(b"link:" + os.readlink(path).encode("utf-8", "surrogateescape"))
        else:
            with open(path, "rb") as f:
                for block in iter(lambda: f.read(1 << 20), b""):
                    h.update(block)
    except (FileNotFoundError, IsADirectoryError, NotADirectoryError):
        return b"gone"
    return h.hexdigest().encode()


def _top(root):
    try:
        return _git(root, "rev-parse", "--show-toplevel").decode("utf-8", "surrogateescape").strip() or None
    except (OSError, subprocess.CalledProcessError):
        return None


def _status(top):
    st = _git(top, "status", "--porcelain=v1", "-z", "--untracked-files=all", "--no-renames")
    return [rec for rec in st.split(b"\0") if len(rec) >= 4]


def _git_tree(top, h):
    try:
        h.update(_git(top, "rev-parse", "HEAD^{tree}"))
    except subprocess.CalledProcessError:        # no commit yet
        h.update(b"no-head")
    for rec in _status(top):
        path = rec[3:]
        if path.decode("utf-8", "surrogateescape") in BUILD_WRITES:
            continue
        h.update(rec[:3] + path + b"\0" + _bytes_of(os.path.join(top.encode("utf-8", "surrogateescape"), path)) + b"\n")


def _walk_tree(root, h, aside=None):
    for d, ds, fs in os.walk(root):
        ds[:] = sorted(x for x in ds if x not in SKIP)
        for f in sorted(fs):
            if f.endswith((".pyc", ".tmp")):
                continue
            p = os.path.join(d, f)
            if os.path.relpath(p, root).replace(os.sep, "/") in BUILD_WRITES:
                continue
            if aside and aside(os.path.relpath(p, root).replace(os.sep, "/")):
                continue
            h.update(os.path.relpath(p, root).encode("utf-8", "surrogateescape") + b"\0" + _bytes_of(p) + b"\n")


def fingerprint(root=None):
    """A hex string standing for every input of the check and the build as the files are now (STYLE 1)."""
    root = os.path.abspath(root or store.ROOT)
    h = hashlib.sha1(f"bib-run {FORMAT} {sys.version_info[0]}.{sys.version_info[1]}\n".encode())
    seen = set()
    for r in (root, CODE):
        top = _top(r)
        key = top or r
        if key in seen:
            continue
        seen.add(key)
        h.update(b"tree\0")
        if top:
            _git_tree(top, h)
        else:
            _walk_tree(r, h)
    return h.hexdigest()


# Under the data's root, what the check's kept sheets do not depend on (sheets.py): lists/ (its files' own digests stand
# for them there), the records and rules of the work, the tests.
ASIDE = ("lists/", "inbox/merged/", "inbox/superseded/", "inbox/held/", "notes/book-checks/", "notes/aapd-reading/",
         "notes/ddf-reading/", "notes/frus-reading/", "notes/reread-trial/", "notes/places/", "notes/names/", "notes/guide/",
         "rules/", "work/", "archive/", "tests/", "CLAUDE.md", "README.md", "published.yaml")
OPENED = ("inbox/", "notes/")                    # the directories with some of it aside: taken a level deeper


def _aside(rel):
    return rel.startswith(ASIDE) or (rel.startswith("inbox/") and rel.count("/") == 1)      # the patches waiting


def _git_context(top, root, h):
    pre = os.path.relpath(root, top).replace(os.sep, "/")
    pre = "" if pre == "." else pre + "/"
    for d in ("",) + OPENED:
        try:
            got = _git(top, "ls-tree", "-z", "HEAD", *([pre + d] if pre + d else []))
        except subprocess.CalledProcessError:    # no commit yet
            got = b""
        for rec in got.split(b"\0"):
            meta, _, path = rec.partition(b"\t")
            rel = path.decode("utf-8", "surrogateescape")[len(pre):] + ("/" if b" tree " in meta else "")
            if meta and rel not in OPENED and not _aside(rel):
                h.update(rec + b"\n")
    for rec in _status(top):
        rel = rec[3:].decode("utf-8", "surrogateescape")
        if rel.startswith(pre) and rel not in BUILD_WRITES and not _aside(rel[len(pre):]):
            h.update(rec + b"\0" + _bytes_of(os.path.join(top.encode("utf-8", "surrogateescape"), rec[3:])) + b"\n")


def context(root=None):
    """A hex string for every file outside lists/ that the check's reading of one entry may depend on, the code's
    included (sheets.py, STYLE 1): as fingerprint(), less ASIDE. None where the tree cannot be read so."""
    root = os.path.abspath(root or store.ROOT)
    h = hashlib.sha1(f"bib-context {FORMAT}\n".encode())
    for r in dict.fromkeys((os.path.realpath(root), os.path.realpath(CODE))):
        h.update(b"tree\0")
        top = _top(r)
        if top:
            _git_context(os.path.realpath(top), r, h)
        elif any(os.path.islink(os.path.join(d, x)) for d, ds, _ in os.walk(r) for x in ds):
            return None                          # directories elsewhere, linked in (tests/ab.py's trees): not followed
        else:
            _walk_tree(r, h, _aside)
    return h.hexdigest()


# ---------------------------------------------------------------- records (STYLE 5)

def _path(name):
    return os.path.join(folder(), name)


def read_json(name):
    try:
        with open(_path(name), encoding="utf-8") as f:
            got = json.load(f)
        return got if isinstance(got, dict) and got.get("format") == FORMAT else {}
    except (OSError, ValueError):
        return {}


def write_json(name, data):
    os.makedirs(folder(), exist_ok=True)
    store.atomic_write(_path(name), json.dumps(dict(data, format=FORMAT), indent=1, ensure_ascii=False))


def _write_bytes(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = f"{path}.{os.getpid()}.tmp"
    try:
        with open(tmp, "wb") as f:
            f.write(data)
        os.replace(tmp, path)
    except BaseException:
        with contextlib.suppress(OSError):
            os.remove(tmp)
        raise


# ---------------------------------------------------------------- the check on record (STYLE 2)

def check_passed(fp):
    """The record of a check that passed on these inputs, or None."""
    rec = read_json("check.json")
    return rec if fp and rec.get("fingerprint") == fp else None


def record_check(fp):
    if fp:
        write_json("check.json", {"fingerprint": fp, "at": now()})


# ---------------------------------------------------------------- one at a time (STYLE 4)

class Busy(Exception):
    pass


_HELD = {}


@contextlib.contextmanager
def lock(what):
    """.cache/run/lock for the run; Busy where another process holds it. The same process may take it again."""
    import fcntl
    if _HELD.get("f"):
        yield
        return
    os.makedirs(folder(), exist_ok=True)
    f = open(_path("lock"), "a+", encoding="utf-8")
    try:
        fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        f.seek(0)
        holder = f.read().strip()
        f.close()
        raise Busy(holder or "another process")
    f.seek(0)
    f.truncate()
    f.write(f"pid {os.getpid()}, {what}, since {now()}\n")
    f.flush()
    _HELD["f"] = f
    try:
        yield
    finally:
        _HELD.pop("f", None)
        with contextlib.suppress(OSError):
            f.seek(0)
            f.truncate()
        f.close()                          # the lock goes with the file


def holder():
    """Who holds the lock now ('pid 123, prcheck, since ...'), or ''."""
    import fcntl
    p = _path("lock")
    if not os.path.exists(p):
        return ""
    with open(p, "a+", encoding="utf-8") as f:
        try:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            f.seek(0)
            return f.read().strip() or "another process"
        fcntl.flock(f, fcntl.LOCK_UN)
    return ""


# ---------------------------------------------------------------- a build's stages (STYLE 3)

class Stages:
    """No record: every stage runs, nothing is kept (a page or two built alone, the tests)."""
    resumed = False

    def skip(self, name):
        return False

    def finish(self, name, written, carry):
        pass

    def put(self, key, obj):
        pass

    def get(self, key):
        raise KeyError(key)

    def drop(self, prefix):
        pass

    def restore(self):
        return None

    def complete(self, carry):
        pass


def _key(which):
    return "all" if not which else "".join(c if c.isalnum() or c in "-_" else "_" for c in which)


class Build(Stages):
    """A build's progress on disk: the stages finished in order, with the pages each wrote and the state after the
    last (build.carry). resume: take up a record on the same inputs; else start a new one."""

    def __init__(self, which, fp, resume=False, say=None):
        self.which, self.fp = which, fp
        self.path = _path(f"build-{_key(which)}.pickle")
        self.side = _path(f"build-{_key(which)}")
        self.say = say or (lambda line: None)
        self.done, self.carry, self.started = {}, None, now()
        self.resumed = False
        old = self._load() if resume else None
        why = None
        if resume:
            if not old:
                why = "no build on record"
            elif old.get("fingerprint") != fp:
                why = "the inputs changed since the build on record"
            else:
                bad = self._broken(old["done"])
                if bad:
                    why = f"{bad}, written by a stage finished, is gone or changed"
        if old and not why:
            self.done, self.carry, self.started = old["done"], old["carry"], old.get("started") or now()
            self.resumed = True
            fin = old.get("complete")
            self.say(f"resuming the build of {old.get('started')}: {len(self.done)} stages finished"
                     + (f", the whole build at {fin}" if fin else ""))
        else:
            if resume:
                self.say(f"{why}: building from the start")
            self._clear()
            self._save(None)

    def _load(self):
        try:
            with open(self.path, "rb") as f:
                got = pickle.load(f)
            return got if isinstance(got, dict) and got.get("format") == FORMAT else None
        except Exception:                  # noqa: BLE001: a record that will not read is no record
            return None

    def _broken(self, done):
        """The first page a finished stage wrote that is gone or not as it was written, or None."""
        for files in done.values():
            for rel, size in files:
                p = os.path.join(store.ROOT, rel)
                try:
                    if os.path.getsize(p) != size:
                        return rel
                except OSError:
                    return rel
        return None

    def _clear(self):
        with contextlib.suppress(OSError):
            os.remove(self.path)
        shutil.rmtree(self.side, ignore_errors=True)

    def _save(self, complete):
        data = {"format": FORMAT, "fingerprint": self.fp, "which": self.which, "started": self.started,
                "done": self.done, "carry": self.carry, "complete": complete}
        _write_bytes(self.path, pickle.dumps(data, protocol=pickle.HIGHEST_PROTOCOL))

    def skip(self, name):
        return name in self.done

    def finish(self, name, written, carry):
        files = []
        for p in written:
            with contextlib.suppress(OSError):
                files.append((os.path.relpath(p, store.ROOT), os.path.getsize(p)))
        self.done[name] = files
        self.carry = carry
        self._save(None)

    def complete(self, carry):
        self.carry = carry
        self._save(now())
        shutil.rmtree(self.side, ignore_errors=True)

    def restore(self):
        return self.carry

    def _side(self, key):
        return os.path.join(self.side, _key(key) + ".pickle.gz")

    def put(self, key, obj):
        _write_bytes(self._side(key), gzip.compress(pickle.dumps(obj, protocol=pickle.HIGHEST_PROTOCOL), 1))

    def get(self, key):
        with open(self._side(key), "rb") as f:
            return pickle.loads(gzip.decompress(f.read()))

    def drop(self, prefix):
        if os.path.isdir(self.side):
            for f in os.listdir(self.side):
                if f.startswith(_key(prefix)):
                    with contextlib.suppress(OSError):
                        os.remove(os.path.join(self.side, f))


def build_record(which=None):
    """The build on record for `which` (None: the whole site): {fingerprint, started, done, complete}, or {}."""
    try:
        with open(_path(f"build-{_key(which)}.pickle"), "rb") as f:
            got = pickle.load(f)
        return got if isinstance(got, dict) and got.get("format") == FORMAT else {}
    except Exception:                      # noqa: BLE001
        return {}
