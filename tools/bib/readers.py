"""STYLE: the readers of one source, two or, with --one, one (rules/running.md, S11; the model trials' `tools/workflow/modeltrial.py`
`setup`, `msetup` and `reid` made a command, S10; work/proposals/queue-rules-2026-12-18.md, section 4).

    ./bib readers setup SOURCE [--commit C] [--dir D]   two worktrees of one commit, D/SOURCE-sonnet and D/SOURCE-haiku
    ./bib readers setup SOURCE --one ...                one worktree, D/SOURCE-sonnet: one Sonnet reader, who rereads
    ./bib readers merge SOURCE [--dir D] [--dry-run]    both readers' work into this tree, the second's ids renamed
    ./bib readers drop SOURCE [--dir D] [--force]       remove the worktrees (after the merge)

1. A worktree is a tree of its own, so each reader has its own inbox, its own ledger (inbox/new-entries.tsv) and its
   own people register (sources/people.yaml), and neither sees the other's work. Both are cut from the same commit
   (the commit is kept in D/SOURCE.json). D is --dir, or $BIB_READERS_DIR, or `readers/` beside the repository.
2. `merge` takes what each reader added, Sonnet's first, then Haiku's: the files it made (patches, witnesses, book
   checks, reports), its new ledger rows, and its new rows in the people register. A tracked file a reader changed
   otherwise is listed and left. A path both readers made, with different text, stops the merge before anything is
   written.
3. A reader's new ids that the tree or its ledger already holds (another list merged since the trees were cut), and the
   second reader's that the first reader's patch holds, are renamed to the next suffix that none of them holds (`-2`, `-3`; a suffix the tree holds is skipped too, Dec. 19, 2026), in every
   file of its own that it made and in its ledger rows. A ledger row belongs to
   a patch by the patch's name as the row carries it: the file name without its date (`frus-1961-09-2-b`); the dated
   name and the file name are taken too.
4. The people register is joined by script: the rows of the tree as it stands, then each reader's new rows in turn. A
   key a reader and the tree both hold is kept once, the first's row (a different row is reported); a key a reader
   changed is changed only where the tree still holds the old row.
5. Nothing is written until the plan is whole (`--dry-run` prints it). `merge` runs under `tools/withlock.sh`, as
   other merges do. Test: tests/unit/test_readers.py.
"""
import fcntl
import json
import os
import re
import subprocess
import sys

from . import store

ORDER = ("sonnet", "haiku")
LEDGER = "inbox/new-entries.tsv"
PEOPLE = "sources/people.yaml"
ROW = re.compile(r"^([^\s#][^:]*):")
SLUG = re.compile(r"^[a-z0-9][a-z0-9.-]*$")
DATED = re.compile(r"^\d{4}-\d\d-\d\d-")


def git(*args, cwd, inp=None):
    return subprocess.run(["git"] + list(args), cwd=cwd, check=True, capture_output=True, text=True,
                          input=inp).stdout


def readers_dir(d=None):
    return os.path.abspath(d or os.environ.get("BIB_READERS_DIR") or os.path.join(store.ROOT, "..", "readers"))


def tree_of(d, source, who):
    return os.path.join(d, "%s-%s" % (source, who))


def meta_path(d, source):
    return os.path.join(d, source + ".json")


def load_meta(d, source):
    p = meta_path(d, source)
    if not os.path.exists(p):
        sys.exit("no readers set up for %s in %s" % (source, d))
    with open(p) as f:
        return json.load(f)


def setup(root, d, source, commit="HEAD", one=False):
    """Two detached worktrees of one commit, or Sonnet's alone. Returns the paths, Sonnet's first."""
    if not SLUG.match(source):
        sys.exit("SOURCE: lower-case letters, digits, dots and hyphens (it names the trees)")
    if os.path.exists(meta_path(d, source)):
        sys.exit("already set up: %s" % meta_path(d, source))
    sha = git("rev-parse", "--verify", commit + "^{commit}", cwd=root).strip()
    os.makedirs(d, exist_ok=True)
    order = ORDER[:1] if one else ORDER
    trees = [tree_of(d, source, w) for w in order]
    for t in trees:
        if os.path.exists(t):
            sys.exit("already there: %s" % t)
    for t in trees:
        git("worktree", "add", "--detach", t, sha, cwd=root)
    with open(meta_path(d, source), "w") as f:
        json.dump({"source": source, "commit": sha, "trees": dict(zip(order, trees)), "merged": False}, f, indent=1)
    return trees


def drop(root, d, source, force=False):
    meta = load_meta(d, source)
    if not meta.get("merged") and not force:
        sys.exit("not merged yet: run `readers merge %s` first (or --force)" % source)
    for t in meta["trees"].values():
        if os.path.exists(t):
            git("worktree", "remove", "--force", t, cwd=root)
    git("worktree", "prune", cwd=root)
    os.remove(meta_path(d, source))


# ------------------------------------------------------------------ what a reader added

def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def lines_of(text):
    return [l for l in text.split("\n") if l != ""]


def added_files(tree):
    """New files of a reader's tree (not git-ignored): relative paths."""
    out = git("ls-files", "--others", "--exclude-standard", "-z", cwd=tree).split("\0")
    return sorted(p for p in out if p and p not in (LEDGER, PEOPLE))


def changed_tracked(tree, commit):
    names = git("diff", "--name-only", "-z", commit, cwd=tree).split("\0")
    return sorted(p for p in names if p and p not in (LEDGER, PEOPLE))


def base_text(root, commit, rel):
    try:
        return git("show", "%s:%s" % (commit, rel), cwd=root)
    except subprocess.CalledProcessError:
        return ""


def new_rows(tree, root, commit):
    """A reader's ledger rows that the commit's ledger lacks."""
    p = os.path.join(tree, LEDGER)
    have = lines_of(read(p)) if os.path.exists(p) else []
    base = lines_of(base_text(root, commit, LEDGER))
    for b in base:
        if b in have:
            have.remove(b)
    return have


def patch_ids(text):
    """The ids a patch adds (a line `id:` in an `add` op's entry); text, so a patch the parser cannot read still counts."""
    import yaml
    try:
        data = yaml.safe_load(text) or {}
    except yaml.YAMLError:
        return []
    return [o["add"]["entry"]["id"] for o in (data.get("ops") or []) if isinstance(o, dict) and "add" in o
            and isinstance((o["add"] or {}).get("entry"), dict) and "id" in o["add"]["entry"]]


def patch_names(rel):
    """The names a ledger row may give a patch: the file name, the stem, the stem without its date."""
    base = os.path.basename(rel)
    stem = base[:-5] if base.endswith(".yaml") else base
    return {base, stem, DATED.sub("", stem)}


def free_id(eid, taken, in_tree=lambda i: False):
    """The first suffix (-2, -3 ...) that neither the ledger, the patches nor the tree holds."""
    stem, k = re.sub(r"-\d+$", "", eid), 2
    while "%s-%d" % (stem, k) in taken or in_tree("%s-%d" % (stem, k)):
        k += 1
    return "%s-%d" % (stem, k)


def rename_in(text, new):
    if not new:
        return text
    pat = re.compile(r"(?<![\w.-])(%s)(?![\w-])" % "|".join(re.escape(k) for k in sorted(new, key=len, reverse=True)))
    return pat.sub(lambda m: new[m.group(1)], text)


# ------------------------------------------------------------------ the people register

def people_rows(text):
    out = {}
    for line in text.split("\n"):
        m = ROW.match(line)
        if m:
            out[m.group(1).strip().strip("'\"")] = line
    return out


def join_people(main_text, base_text_, reader_texts):
    """(text, notes): the tree's register with each reader's new rows added, no key twice."""
    rows = people_rows(main_text)
    base = people_rows(base_text_)
    keep, notes = main_text.rstrip("\n").split("\n") if main_text.strip() else [], []
    for who, text in reader_texts:
        for k, line in people_rows(text).items():
            if base.get(k) == line:
                continue
            if k not in rows:
                rows[k] = line
                keep.append(line)
            elif rows[k] == line:
                continue
            elif k in base and rows[k] == base[k]:
                keep = [line if people_rows(l).get(k) == rows[k] else l for l in keep]
                rows[k] = line
            else:
                notes.append("people %s: the %s reader's row differs from the one kept; its row dropped" % (k, who))
    return "\n".join(keep) + "\n", notes


# ------------------------------------------------------------------ the plan

def plan(root, d, source, in_tree):
    """What `merge` would do: {"files": {rel: text}, "ledger": [lines], "people": text, "notes": [...], "renamed": {...}}.
    `in_tree(id)` says whether the tree holds an id."""
    meta = load_meta(d, source)
    commit = meta["commit"]
    notes, files, renamed = [], {}, {}
    ledger_main = os.path.join(root, LEDGER)
    main_rows = lines_of(read(ledger_main)) if os.path.exists(ledger_main) else []
    taken = {r.split("\t")[2] for r in main_rows if r.count("\t") >= 4}
    works = []
    for who in [w for w in ORDER if w in meta["trees"]]:
        t = meta["trees"][who]
        if not os.path.isdir(t):
            sys.exit("no tree: %s" % t)
        adds = {rel: read(os.path.join(t, rel)) for rel in added_files(t)}
        patches = [rel for rel in adds if re.match(r"inbox/[^/]+\.yaml$", rel)]
        if not patches:
            notes.append("the %s reader has no patch in inbox/" % who)
        for rel in changed_tracked(t, commit):
            notes.append("the %s reader changed %s: left" % (who, rel))
        works.append((who, t, adds, patches, new_rows(t, root, commit)))
    first_ids = set()
    ledger_out, people_in = [], []
    for n, (who, t, adds, patches, rows) in enumerate(works):
        mine = {}
        for rel in patches:
            mine[rel] = patch_ids(adds[rel])
        own = {i for ids in mine.values() for i in ids}
        for r in rows:
            if r.count("\t") >= 4:
                own.add(r.split("\t")[2])
        new = {}
        for eid in sorted(own):
            if eid in taken or eid in first_ids or in_tree(eid):
                new[eid] = None
        used = taken | first_ids | own
        for eid in list(new):
            new[eid] = free_id(eid, used, in_tree)
            used.add(new[eid])
        renamed[who] = new
        for rel, text in adds.items():
            out = rename_in(text, new)
            if rel in files and files[rel] != out:
                sys.exit("both readers made %s, with different text: stopped, nothing written" % rel)
            ex = os.path.join(root, rel)
            if os.path.exists(ex) and read(ex) != out:
                sys.exit("%s is in the tree already, with different text: stopped, nothing written" % rel)
            files[rel] = out
        names = set().union(*[patch_names(p) for p in patches]) if patches else set()
        for r in rows:
            p = r.split("\t")
            if len(p) < 5:
                notes.append("the %s reader's ledger line has too few fields: dropped (%s)" % (who, r[:60]))
                continue
            if p[2] in new and p[4] not in names:
                notes.append("%s: a ledger row under the patch name %r, which no patch of the %s reader has; renamed with its id"
                             % (p[2], p[4], who))
            p[2] = new.get(p[2], p[2])
            ledger_out.append("\t".join(p))
            taken.add(p[2])
        first_ids |= {new.get(i, i) for i in own}
        taken |= {new.get(i, i) for i in own}
        pt = os.path.join(t, PEOPLE)
        people_in.append((who, read(pt) if os.path.exists(pt) else ""))
    main_people = os.path.join(root, PEOPLE)
    people, pn = join_people(read(main_people) if os.path.exists(main_people) else "",
                             base_text(root, commit, PEOPLE), people_in)
    return {"files": files, "ledger": ledger_out, "people": people, "notes": notes + pn,
            "renamed": renamed, "commit": commit}


def apply(root, d, source, pl):
    for rel, text in pl["files"].items():
        p = os.path.join(root, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
    if pl["ledger"]:
        p = os.path.join(root, LEDGER)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "a+", encoding="utf-8") as f:   # the lock the ledger's own commands take
            fcntl.flock(f, fcntl.LOCK_EX)
            try:
                f.seek(0)
                have = set(lines_of(f.read()))
                f.seek(0, os.SEEK_END)
                f.write("".join(l + "\n" for l in pl["ledger"] if l not in have))
            finally:
                fcntl.flock(f, fcntl.LOCK_UN)
    pp = os.path.join(root, PEOPLE)
    if os.path.exists(pp) or pl["people"].strip():
        with open(pp, "w", encoding="utf-8") as f:
            f.write(pl["people"])
    meta = load_meta(d, source)
    meta["merged"] = True
    with open(meta_path(d, source), "w") as f:
        json.dump(meta, f, indent=1)


def report(pl):
    print("%d files, %d ledger rows, people register %d rows" % (len(pl["files"]), len(pl["ledger"]),
                                                                  len(people_rows(pl["people"]))))
    for who, new in pl["renamed"].items():
        for a, b in new.items():
            print("  %s reader: %s -> %s" % (who, a, b))
    for n in pl["notes"]:
        print("  note: " + n)


def main(a):
    """a.what: setup | merge | drop; a.source, a.dir, a.commit, a.dry_run, a.force."""
    root, d = store.ROOT, readers_dir(a.dir)
    if a.what == "setup":
        for t in setup(root, d, a.source, a.commit, getattr(a, "one", False)):
            print(t)
        print("each tree has its own inbox, ledger and people register")
        return 0
    if a.what == "drop":
        drop(root, d, a.source, a.force)
        print("removed the trees of %s" % a.source)
        return 0
    if load_meta(d, a.source).get("merged") and not a.dry_run:
        sys.exit("already merged: %s" % a.source)
    series = store.Series()
    pl = plan(root, d, a.source, lambda i: bool(series.get(i)))
    report(pl)
    if a.dry_run:
        return 0
    apply(root, d, a.source, pl)
    print("merged; `./bib patch-check` each patch, then `./bib readers drop %s`" % a.source)
    return 0
