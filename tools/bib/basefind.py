"""The version of an entry a patch's `base` names, found in git history (merge.find_base, when the tree no longer holds
it), at the speed of a lookup: the same answer as the search it replaces (merge._find_base_slow), found once.

The search it replaces: for each commit that touched lists/<key>, newest first (`git log --format=%H -- lists/<key>`),
`git grep -l 'id: <eid>$'` in that commit's tree, each file it names parsed (`git show`), each entry normalized, the
first whose rev is the base returned. About a quarter of a second a commit, so a base the history does not hold cost
five minutes or more (some 1,000 commits), and patch-check asked up to three times for each edit (patchaudit, the
line's cuts, the dry run): a patch of 47 edits written before a merge took 22 minutes (Nov. 28, 2026).

STYLE
 1. The same answer: the commits in the same order, the files of a commit in its tree's order (the order `git grep -l`
    prints), the same pattern (git's basic regex: `.` any one byte, as in the shell's POSIX locale; the rest of an id
    literal), the same parse (the store's loader, on the text as `git show` gives it, universal newlines) and the
    same normalization; the first match returned, a fresh copy each time. An id with a character the pattern
    would read otherwise (outside a-z 0-9 . - _, or two dots together) is searched the old way (_slow).
 2. Each blob (a file's bytes, by its git id) is read once a run, however many commits share it: `git cat-file
    --batch`, one process. A commit's tree is read the same way. The searches for several entries walk the history
    once (prefetch: patch-check asks for every edit's base before it starts).
 3. Kept between runs (.cache/base/, git-ignored): for each entry, each commit walked, the blobs of that commit whose
    text matches the entry's pattern, and each such blob's entries of that id as parsed (before normalization:
    normalize_entry reads the polity register, which changes). A commit's tree and a blob's bytes never change, so
    nothing kept goes stale; a new commit is walked when first met. A file that does not load is read afresh.
 4. Within a run, an answer is kept by (HEAD, key, id, rev): the history read once a run per HEAD.
"""
import copy
import hashlib
import os
import pickle
import re
import subprocess

from . import store

FORMAT = 1
SAFE_ID = re.compile(r"^[A-Za-z0-9_-]+(\.[A-Za-z0-9_-]+)*$")

_ANSWERS = {}        # (root, head, key, eid, rev) -> entry or None (STYLE 4)
_LOGS = {}           # (root, head, key) -> [commit]
_TREES = {}          # (root, commit, path) -> [(path, blob)]
_MATCH = {}          # (root, blob) -> {eid: bool}
_PARSED = {}         # (root, blob) -> {eid: [raw entry]}
_CAT = {}            # root -> the cat-file process


def clear():
    """Forget what this run has read (tests)."""
    for d in (_ANSWERS, _LOGS, _TREES, _MATCH, _PARSED):
        d.clear()
    for p in _CAT.values():
        try:
            p.stdin.close()
            p.wait(timeout=5)
        except Exception:                    # noqa: BLE001: a process already gone
            pass
    _CAT.clear()


def _git(root, *args):
    return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True)


def head(root):
    p = _git(root, "rev-parse", "HEAD")
    return p.stdout.strip() if p.returncode == 0 else None


def commits(root, key):
    """The commits that touched lists/<key>, newest first: the search's own `git log`, read once a run per HEAD."""
    h = head(root)
    k = (root, h, key)
    if k not in _LOGS:
        _LOGS[k] = _git(root, "log", "--format=%H", "--", f"lists/{key}").stdout.split()
    return _LOGS[k]


def _cat(root):
    p = _CAT.get(root)
    if p is None or p.poll() is not None:
        p = subprocess.Popen(["git", "cat-file", "--batch"], cwd=root, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        _CAT[root] = p
    return p


def _object(root, name):
    """(type, bytes) of a git object named as cat-file reads it ('<commit>:<path>', a blob's id), or (None, None)."""
    p = _cat(root)
    p.stdin.write(name.encode() + b"\n")
    p.stdin.flush()
    line = p.stdout.readline()
    parts = line.split()
    if len(parts) != 3:                      # '<name> missing', 'ambiguous'
        return None, None
    size = int(parts[2])
    data = p.stdout.read(size)
    p.stdout.read(1)
    return parts[1].decode(), data


def _prefix(root):
    k = (root, "prefix")
    if k not in _TREES:
        _TREES[k] = _git(root, "rev-parse", "--show-prefix").stdout.strip()
    return _TREES[k]


def tree(root, commit, key):
    """[(path, blob)] of lists/<key> at commit, in the tree's order, subtrees in place (git grep's order)."""
    k = (root, commit, key)
    if k in _TREES:
        return _TREES[k]
    out = []

    def walk(name, path):
        kind, data = _object(root, name)
        if kind != "tree":
            return
        i = 0
        while i < len(data):
            sp = data.index(b" ", i)
            nul = data.index(b"\0", sp)
            mode, fn = data[i:sp], data[sp + 1:nul].decode("utf-8", "surrogateescape")
            sha = data[nul + 1:nul + 21].hex()
            i = nul + 21
            if mode == b"40000":
                walk(sha, f"{path}/{fn}")
            elif mode != b"160000":          # a submodule: no blob
                out.append((f"{path}/{fn}", sha))
    walk(f"{commit}:{_prefix(root)}lists/{key}", f"lists/{key}")
    _TREES[k] = out
    return out


def _pattern(eid):
    """The bytes regex of `git grep 'id: <eid>$'` in basic syntax: `.` any byte but a newline, the rest literal."""
    return b"id: " + b".".join(re.escape(x.encode()) for x in eid.split(".")) + b"$"


def _scan(root, blob, eids):
    """{eid: whether the blob's text matches its pattern} for these ids (STYLE 2), and the blob's matching entries
    parsed. One pass of one regex over the bytes for all of them."""
    known = _MATCH.setdefault((root, blob), {})
    need = [e for e in eids if e not in known]
    if not need:
        return known
    _, data = _object(root, blob)
    data = data or b""
    pats = {e: re.compile(_pattern(e)[:-1]) for e in need}      # the matched text, held to each id's pattern
    rx = re.compile(b"(?m)" + b"(?:" + b"|".join(_pattern(e)[:-1] for e in need) + b")$")
    hit = set()
    for m in rx.finditer(data):
        t = m.group(0)
        hit |= {e for e, p in pats.items() if p.fullmatch(t)}
    for e in need:
        known[e] = e in hit
    if hit:
        text = data.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")   # as `git show` gives it (text=True)
        doc = store.yaml.load(text, Loader=store._Loader) or {}
        raw = [copy.deepcopy(x) for x in doc.get("entries") or []]
        got = _PARSED.setdefault((root, blob), {})
        for x in doc.get("entries") or []:                     # as the search normalized each, before its id
            store.normalize_entry(x)
        for e in hit:
            got[e] = [r for r in raw if isinstance(r, dict) and r.get("id") == e]
    return known


def _disk(root, key, eid):
    return os.path.join(root, ".cache", "base", hashlib.sha1(f"{key}\0{eid}".encode()).hexdigest() + ".pickle")


def _load(root, key, eid):
    """The kept walk for one entry (STYLE 3): {"commits": {commit: [blob]}, "raw": {blob: [raw entry]}}."""
    try:
        with open(_disk(root, key, eid), "rb") as f:
            d = pickle.load(f)
        if d.get("format") == FORMAT and d.get("loader") == store.LOADER_KIND and d.get("eid") == eid:
            return d
    except (OSError, EOFError, pickle.UnpicklingError, ValueError, TypeError, AttributeError):
        pass
    return {"format": FORMAT, "loader": store.LOADER_KIND, "eid": eid, "commits": {}, "raw": {}}


def _save(root, key, eid, d):
    path = _disk(root, key, eid)
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        tmp = f"{path}.{os.getpid()}.tmp"
        with open(tmp, "wb") as f:
            pickle.dump(d, f, protocol=pickle.HIGHEST_PROTOCOL)
        os.replace(tmp, path)
    except OSError:
        pass


def _normal(raw):
    return store.normalize_entry(copy.deepcopy(raw))


def prefetch(pairs, root=None):
    """Find the bases of several entries in one walk of the history: pairs [(eid, rev)]; the answers kept for
    history_base (STYLE 2, 4). An id the pattern would read otherwise is left to history_base's old search."""
    root = root or store.ROOT
    by_key = {}
    for eid, rev in pairs:
        if not (isinstance(eid, str) and SAFE_ID.match(eid) and ".." not in eid):
            continue
        by_key.setdefault(eid.split(".", 1)[0], []).append((eid, rev))
    for key, ps in by_key.items():
        h = head(root)
        todo = {}
        for eid, rev in ps:
            if (root, h, key, eid, rev) not in _ANSWERS:
                todo.setdefault(eid, set()).add(rev)
        if not todo:
            continue
        kept = {eid: _load(root, key, eid) for eid in todo}
        dirty = set()
        open_ = {eid: set(revs) for eid, revs in todo.items()}
        for c in commits(root, key):
            if not open_:
                break
            fresh = [eid for eid in open_ if c not in kept[eid]["commits"]
                     or any(b not in kept[eid]["raw"] for b in kept[eid]["commits"][c])]
            if fresh:
                files = tree(root, c, key)
                for eid in fresh:
                    kept[eid]["commits"][c] = []
                for _, blob in files:
                    m = _scan(root, blob, fresh)
                    for eid in fresh:
                        if m[eid]:
                            kept[eid]["commits"][c].append(blob)
                            if blob not in kept[eid]["raw"]:
                                kept[eid]["raw"][blob] = _PARSED[(root, blob)][eid]
                dirty |= set(fresh)
            for eid in list(open_):
                for blob in kept[eid]["commits"][c]:
                    for raw in kept[eid]["raw"][blob]:
                        e = _normal(raw)
                        r = store.rev(e)
                        if r in open_[eid]:
                            _ANSWERS[(root, h, key, eid, r)] = e
                            open_[eid].discard(r)
                if not open_[eid]:
                    del open_[eid]
        for eid, revs in open_.items():             # the whole history walked: not there
            for r in revs:
                _ANSWERS[(root, h, key, eid, r)] = None
        for eid in dirty:
            _save(root, key, eid, kept[eid])


def keep(eid, rev, entry, root=None):
    """The answer for (eid, rev) where the caller already holds it: the entry as it stands, before an op changes it."""
    if isinstance(eid, str) and SAFE_ID.match(eid) and ".." not in eid:
        root = root or store.ROOT
        _ANSWERS[(root, head(root), eid.split(".", 1)[0], eid, rev)] = copy.deepcopy(entry)


def history_base(eid, rev, root=None):
    """The first version of entry eid whose rev is rev in the history, newest commit first, or None: merge's search
    (_slow), the same answer (STYLE 1), a fresh copy each call."""
    root = root or store.ROOT
    if not (isinstance(eid, str) and SAFE_ID.match(eid) and ".." not in eid):
        return _slow(eid, rev, root)
    key = eid.split(".", 1)[0]
    k = (root, head(root), key, eid, rev)
    if k not in _ANSWERS:
        prefetch([(eid, rev)], root)
    hit = _ANSWERS.get(k)
    return copy.deepcopy(hit) if hit is not None else None


def _slow(eid, rev, root):
    """The search as it was (merge.find_base before Nov. 28, 2026), for an id the pattern would read otherwise."""
    key = eid.split(".", 1)[0]
    log = _git(root, "log", "--format=%H", "--", f"lists/{key}")
    for commit in log.stdout.split():
        files = _git(root, "grep", "-l", f"id: {eid}$", commit, "--", f"lists/{key}")
        for line in files.stdout.splitlines():
            path = line.split(":", 1)[1]
            text = _git(root, "show", f"{commit}:{path}").stdout
            doc = store.yaml.load(text, Loader=store._Loader) or {}
            for e in doc.get("entries") or []:
                e = store.normalize_entry(e)
                if e.get("id") == eid and store.rev(e) == rev:
                    return e
    return None
