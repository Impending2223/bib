"""STYLE: the run log, notes/runs.tsv: one row an agent run (work/proposals/workflow-efficiency.md, section 3,
script 1, and section 4, "What to measure"). The session adds a row when an agent reports.

    python3 tools/workflow/runs.py add --run NAME --role reader --model sonnet --tokens 310000 --calls 140 \\
        --minutes 55 --pages 42 --source 'FRUS 1961, Feb., list 2' --patch inbox/2026-12-16-frus-1961-02-2.yaml
    python3 tools/workflow/runs.py add --run NAME-audit --role auditor --model opus --tokens 400000 \\
        --faults 'date:2 thread:1' --note 'one op sent back'
    python3 tools/workflow/runs.py show [--role auditor] [--prefix frus-1961-02]
    python3 tools/workflow/runs.py sum [--prefix frus-1961-02] [--depth 3]

1. Columns: date, run, role (reader, auditor, merger, job), model, source (the list or source read), tokens,
   calls (tool calls), minutes, pages (pages read), ops (by kind, "add:12 edit:3 cite:5"), new (new entries),
   faults (audit faults by kind, "date:2 thread:1"), note. A figure not known is left empty, not 0.
2. `--patch PATH` (repeatable: a run that wrote several patches) fills ops and new from the patch itself: each op
   counted by its kind (the op's key), new entries the `add` ops. A path not found as given is looked for under
   the repository and then in inbox/merged/, where a merged patch goes. `--ops` and `--new` give them by hand
   where there is no patch (new, if not given, the `add` count of `--ops`); neither may be given with `--patch`.
3. `--faults` is entered as the auditor's note gives it. Kinds are free words; counts whole numbers.
4. A run name is logged once: `add` refuses a name already in the log, unless `--replace` (the old row goes).
5. `sum` groups rows by run name: by default the name less a trailing role word (-reader, -read, -audit, -auditor,
   -merge, -merger, -job), so that a reader's run and its audit fall together; `--depth N` groups instead by the
   name's first N dash-separated parts (the odd and the even lists of a trial). For each group: tokens per new
   entry, reader and auditor rows together (new entries from every row of the group); audit faults per 100 ops,
   the faults from auditor rows over the ops of reader rows, in all and by kind. A group with no new entries or
   no reader ops shows "-".
6. Tabs and line breaks in a value become spaces, so the file stays one row a line.
"""
import argparse
import collections
import datetime
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bib import store  # noqa: E402

ROOT = store.ROOT
LOG = os.path.join(ROOT, "notes", "runs.tsv")
COLUMNS = ["date", "run", "role", "model", "source", "tokens", "calls", "minutes", "pages", "ops", "new",
           "faults", "note"]
ROLES = ("reader", "auditor", "merger", "job")
ROLE_SUFFIX = re.compile(r"-(reader|read|audit|auditor|merge|merger|job)$")


# --- counts as text: "add:12 edit:3" ---

def fmt_counts(c):
    """A Counter as "kind:n kind:n", the largest first, then by name."""
    return " ".join("%s:%d" % (k, n) for k, n in sorted(c.items(), key=lambda kv: (-kv[1], kv[0])) if n)


def parse_counts(s):
    """"date:2 thread:1" (commas also allowed) as a Counter. Raises ValueError on a part that is not kind:n."""
    c = collections.Counter()
    for part in re.split(r"[\s,]+", (s or "").strip()):
        if not part:
            continue
        m = re.fullmatch(r"([^:\s]+):(\d+)", part)
        if not m:
            raise ValueError("not kind:count: %r" % part)
        c[m.group(1)] += int(m.group(2))
    return c


# --- the patch ---

def find_patch(path):
    for p in (path, os.path.join(ROOT, path), os.path.join(ROOT, "inbox", "merged", os.path.basename(path))):
        if os.path.isfile(p):
            return p
    raise FileNotFoundError("no patch %s (looked as given, under %s, and in inbox/merged/)" % (path, ROOT))


def count_ops(data):
    """A patch's data -> (ops by kind, new entries). An op is a mapping of one key, its kind; new entries are
    the `add` ops."""
    ops = collections.Counter()
    for op in (data.get("ops") or []) if isinstance(data, dict) else []:
        if isinstance(op, dict) and op:
            ops[next(iter(op))] += 1
    return ops, ops["add"]


def count_patches(paths):
    ops = collections.Counter()
    for p in paths:
        o, _ = count_ops(store.load_yaml(find_patch(p)))
        ops += o
    return ops, ops["add"]


# --- the log ---

def clean(v):
    return re.sub(r"[\t\r\n]+", " ", "" if v is None else str(v)).strip()


def read_log(path=LOG):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    if not lines:
        return []
    head = lines[0].split("\t")
    return [dict(zip(head, ln.split("\t"))) for ln in lines[1:] if ln.strip()]


def write_log(rows, path=LOG):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write("\t".join(COLUMNS) + "\n")
        for r in rows:
            f.write("\t".join(clean(r.get(k)) for k in COLUMNS) + "\n")
    os.replace(tmp, path)


def make_row(run, role, model, date=None, source="", tokens=None, calls=None, minutes=None, pages=None,
             patches=(), ops=None, new=None, faults=None, note=""):
    """A row of the log from an agent's report. ops and faults as text ("add:12 edit:3") or Counters."""
    if role not in ROLES:
        raise ValueError("role must be one of %s, not %r" % (", ".join(ROLES), role))
    if not run or not model:
        raise ValueError("a run needs a name and a model")
    if patches:
        if ops is not None or new is not None:
            raise ValueError("give --patch or --ops/--new, not both")
        ops, new = count_patches(patches)
    if isinstance(ops, str):
        ops = parse_counts(ops)
    if new is None and ops:
        new = ops["add"]
    if isinstance(faults, str):
        faults = parse_counts(faults)
    for k, v in (("tokens", tokens), ("calls", calls), ("minutes", minutes), ("pages", pages), ("new", new)):
        if v is not None and (not isinstance(v, (int, float)) or v < 0):
            raise ValueError("%s must be a number not below 0, not %r" % (k, v))
    num = lambda v: "" if v is None else ("%g" % v)  # noqa: E731
    return {"date": date or datetime.date.today().isoformat(), "run": run, "role": role, "model": model,
            "source": source, "tokens": num(tokens), "calls": num(calls), "minutes": num(minutes),
            "pages": num(pages), "ops": fmt_counts(ops) if ops else "", "new": num(new),
            "faults": fmt_counts(faults) if faults else "", "note": note}


def add(row, path=LOG, replace=False):
    rows = read_log(path)
    same = [r for r in rows if r.get("run") == row["run"]]
    if same and not replace:
        raise ValueError("run %s is already logged (%s, %s); --replace to put this row in its place"
                         % (row["run"], same[0].get("date"), same[0].get("role")))
    rows = [r for r in rows if r.get("run") != row["run"]] + [row]
    write_log(rows, path)
    return row


# --- reading it back ---

def select(rows, role=None, prefix=None):
    return [r for r in rows if (not role or r.get("role") == role) and (not prefix or r.get("run", "").startswith(prefix))]


def group_of(run, depth=None):
    if depth:
        return "-".join(run.split("-")[:depth])
    return ROLE_SUFFIX.sub("", run)


def figure(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return 0.0


def summarize(rows, depth=None):
    """rows -> {group: {...}}, in the order the groups first appear (rule 5)."""
    out = collections.OrderedDict()
    for r in rows:
        g = out.setdefault(group_of(r.get("run", ""), depth), {
            "runs": 0, "tokens": 0.0, "new": 0.0, "reader_ops": 0, "faults": collections.Counter()})
        g["runs"] += 1
        g["new"] += figure(r.get("new"))
        if r.get("role") in ("reader", "auditor"):
            g["tokens"] += figure(r.get("tokens"))
        if r.get("role") == "reader":
            g["reader_ops"] += sum(parse_counts(r.get("ops")).values())
        if r.get("role") == "auditor":
            g["faults"] += parse_counts(r.get("faults"))
    for g in out.values():
        g["tokens_per_new"] = g["tokens"] / g["new"] if g["new"] else None
        n = g["reader_ops"]
        g["faults_per_100"] = 100 * sum(g["faults"].values()) / n if n else None
        g["faults_per_100_by_kind"] = {k: 100 * v / n for k, v in g["faults"].items()} if n else {}
    return out


def table(rows, cols):
    w = [max([len(c)] + [len(str(r.get(c, ""))) for r in rows]) for c in cols]
    lines = ["  ".join(c.ljust(n) for c, n in zip(cols, w)).rstrip()]
    lines += ["  ".join(str(r.get(c, "")).ljust(n) for c, n in zip(cols, w)).rstrip() for r in rows]
    return "\n".join(lines)


def show_sum(summary):
    rows = []
    for name, g in summary.items():
        rows.append({
            "group": name, "runs": g["runs"], "tokens r+a": "%d" % g["tokens"], "new": "%d" % g["new"],
            "tokens/new": "-" if g["tokens_per_new"] is None else "%.0f" % g["tokens_per_new"],
            "reader ops": g["reader_ops"],
            "faults/100 ops": "-" if g["faults_per_100"] is None else "%.1f" % g["faults_per_100"],
            "by kind": " ".join("%s:%.1f" % (k, v) for k, v in sorted(g["faults_per_100_by_kind"].items(),
                                                                       key=lambda kv: (-kv[1], kv[0]))),
        })
    return table(rows, ["group", "runs", "tokens r+a", "new", "tokens/new", "reader ops", "faults/100 ops",
                        "by kind"])


def main(argv=None):
    ap = argparse.ArgumentParser(description="The run log, notes/runs.tsv (see this file's STYLE).")
    ap.add_argument("--log", default=LOG, help="the log's path (default notes/runs.tsv)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add", help="add a row for an agent run")
    a.add_argument("--run", required=True)
    a.add_argument("--role", required=True, choices=ROLES)
    a.add_argument("--model", required=True)
    a.add_argument("--date", help="YYYY-MM-DD (default today)")
    a.add_argument("--source", default="", help="the list or source read")
    a.add_argument("--tokens", type=int)
    a.add_argument("--calls", type=int, help="tool calls")
    a.add_argument("--minutes", type=float)
    a.add_argument("--pages", type=int, help="pages read")
    a.add_argument("--patch", action="append", default=[], help="a patch the run wrote (repeatable)")
    a.add_argument("--ops", help="ops by kind, 'add:12 edit:3', where there is no patch")
    a.add_argument("--new", type=int, help="new entries, where there is no patch")
    a.add_argument("--faults", help="audit faults by kind, 'date:2 thread:1'")
    a.add_argument("--note", default="")
    a.add_argument("--replace", action="store_true", help="replace the row of a run already logged")
    s = sub.add_parser("show", help="the table")
    s.add_argument("--role", choices=ROLES)
    s.add_argument("--prefix", help="runs whose name starts so")
    m = sub.add_parser("sum", help="per group of runs: tokens per new entry, faults per 100 ops")
    m.add_argument("--role", choices=ROLES)
    m.add_argument("--prefix")
    m.add_argument("--depth", type=int, help="group by the run name's first N dash-separated parts")
    o = ap.parse_args(argv)
    try:
        if o.cmd == "add":
            row = make_row(o.run, o.role, o.model, o.date, o.source, o.tokens, o.calls, o.minutes, o.pages,
                           o.patch, o.ops, o.new, o.faults, o.note)
            add(row, o.log, o.replace)
            print(table([row], COLUMNS))
        elif o.cmd == "show":
            print(table(select(read_log(o.log), o.role, o.prefix), COLUMNS))
        else:
            print(show_sum(summarize(select(read_log(o.log), o.role, o.prefix), o.depth)))
    except (ValueError, FileNotFoundError) as e:
        print("runs.py: %s" % e, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
