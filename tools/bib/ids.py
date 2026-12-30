"""The ids the lists hold, and nothing else: for the commands that ask only whether an id is taken (`./bib new-id`,
`./bib ledger add`), which readers run most, without reading the whole series.

STYLE
 1. Ids(): `lists` (store.List, without entries) and `get(id)`, true for an entry's id or alias, as store.Series.get is.
 2. Each file's ids are kept in .cache/ids.pickle (git-ignored; safe to delete) with the sha1 of the file's bytes; every
    file's bytes are hashed at every run, and a file that changed is read again, so an id merged a moment ago is seen.
 3. The kept file is written whole under a name of the process's own, then put in place: of two runs at once the last to
    finish leaves its own, and what it holds is true of the bytes it names.
"""
import hashlib
import os
import pickle

from . import store

FORMAT = 1


def _kept():
    return os.path.join(store.ROOT, ".cache", "ids.pickle")


def _read():
    try:
        with open(_kept(), "rb") as f:
            got = pickle.load(f)
        return got["files"] if got["format"] == FORMAT else {}
    except Exception:                      # noqa: BLE001: a file that will not read keeps nothing
        return {}


def _write(files):
    tmp = f"{_kept()}.{os.getpid()}.tmp"
    try:
        os.makedirs(os.path.dirname(tmp), exist_ok=True)
        with open(tmp, "wb") as f:
            pickle.dump({"format": FORMAT, "files": files}, f, protocol=pickle.HIGHEST_PROTOCOL)
        os.replace(tmp, _kept())
    except OSError:
        try:
            os.remove(tmp)
        except OSError:
            pass


class Ids:
    def __init__(self, root=None):
        root = root or store.ROOT
        old, new = _read(), {}
        self.lists, self._ids = {}, set()
        for meta in store.load_yaml(os.path.join(root, "series.yaml"))["lists"]:
            at = os.path.join(root, "lists", meta["key"])
            if not os.path.exists(os.path.join(at, "list.yaml")):
                continue
            lst = self.lists[meta["key"]] = store.List(meta["key"], store.load_yaml(os.path.join(at, "list.yaml")), meta)
            for s in lst.walk():
                if not s.file:
                    continue
                path = os.path.join(at, s.file)
                rel, sig = os.path.relpath(path, root), store.file_digest(path)
                hit = old.get(rel)
                if not hit or hit[0] != sig or sig is None:
                    es = (store.load_yaml(path) or {}).get("entries") or []
                    # the digest again: a file rewritten between the two readings is kept under neither
                    hit = (sig if store.file_digest(path) == sig else None,
                           [str(x) for e in es for x in [e["id"]] + store.as_list(e.get("aliases"))])
                new[rel] = hit
                self._ids.update(hit[1])
        if new != old:
            _write(new)

    def get(self, eid):
        return eid in self._ids
