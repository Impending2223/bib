"""The governing documents: their map, limits, rule numbers and keys (rules/README.md).

    ./bib rules                check the map, the limits, the numbers and keys, the wraps, the owner's words,
                               the queue and the questions; exit 1 on an error
    ./bib rules stamp          renumber the rules of every file in RULE_FILES (C content.md, L languages.md,
                               N newspapers.md, T territory.md, S running.md), recompute their keys, rewrite
                               references to them, and refresh the quotations of rule C1
    ./bib rules find KEY       the rule with that key now, or the commit where the key last appeared
    ./bib rules show C7        print one rule

STYLE
 1. rules/README.md is the statement of the map and the limits; this module reads both from it (the table under
    "## The map", the table under "## Limits"), so that they are written down once.
 2. A rule starts with a line "**C7 [1d50]. Title.** text" and runs to the next rule or the next heading. Its key is
    the first four hex digits of the SHA-1 of its text, with the label and key taken off, references to other rules
    (C9, S4, C7a) replaced by one token, and white space folded: renumbering other rules never changes a key.
 3. A new rule may be written with any label not yet used ("C7a") and the key "[new]"; stamp numbers it in order and
    rewrites every reference to the old labels. References are rewritten in rules/, work/ and CLAUDE.md for every
    prefix, and in notes/guide/*.md for all but S. A rule file that does not exist has no rules.
 4. Reading briefs quote rule C1 whole, as '**Rule C1 of `rules/content.md`, whole:** "..."'; stamp refreshes it
    and the check compares it.
 5. The owner's words (rules/owner-words/*.md) may only grow: the file at HEAD must be a prefix of the file now.
"""
import datetime
import fnmatch
import glob
import hashlib
import os
import re
import subprocess
import sys

try:
    from . import asks
except ImportError:               # run as a file
    import asks

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RULE_FILES = {"C": "rules/content.md", "L": "rules/languages.md", "N": "rules/newspapers.md",
              "T": "rules/territory.md", "S": "rules/running.md"}
PREFIXES = "".join(RULE_FILES)
RULE_RE = re.compile(r"^\*\*([%s])(\w+) \[([0-9a-f]{4}|new)\]\. " % PREFIXES)
REF_RE = re.compile(r"\b([%s])(\d{1,3}[a-z]?)\b(?!\.\d)" % PREFIXES)  # not a section number, T12.1
GUIDE_PREFIXES = "CLNT"  # the prefixes whose references are checked and rewritten in notes/guide/
QUOTE_RE = re.compile(r'(\*\*Rule C1 of `rules/content\.md`, whole:\*\* ")(.*)("\s*)$')
GOVERNED_DIRS = ("rules", "work")


def _read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


def _write(rel, text):
    with open(os.path.join(ROOT, rel), "w", encoding="utf-8") as f:
        f.write(text)


def _norm(text):
    text = REF_RE.sub("#", text)
    text = re.sub(r"\[[0-9a-f]{4}\]", "", text)
    return " ".join(text.split())


def _key(body):
    return hashlib.sha1(_norm(body).encode("utf-8")).hexdigest()[:4]


def parse_rules(prefix):
    """[(label, key, start line, end line, body)] of a rule file; body is the text after 'label [key]. '."""
    if not os.path.exists(os.path.join(ROOT, RULE_FILES[prefix])):
        return []
    lines = _read(RULE_FILES[prefix]).split("\n")
    rules, cur = [], None
    for i, line in enumerate(lines):
        m = RULE_RE.match(line)
        if m or line.startswith("#"):
            if cur:
                rules.append(cur)
                cur = None
        if m:
            if m.group(1) != prefix:
                continue
            cur = [m.group(2), m.group(3), i, i + 1, line[m.end():]]
        elif cur is not None:
            cur[3] = i + 1
            cur[4] += "\n" + line
    if cur:
        rules.append(cur)
    out = []
    for label, key, a, b, body in rules:
        out.append((label, key, a, b, body.rstrip("\n")))
    return out


def _governed_md(with_guides=True):
    files = ["CLAUDE.md"]
    for d in GOVERNED_DIRS:
        for p in sorted(glob.glob(os.path.join(ROOT, d, "**", "*.md"), recursive=True)):
            rel = os.path.relpath(p, ROOT)
            if rel.startswith("rules/owner-words/"):
                continue
            files.append(rel)
    if with_guides:
        files += sorted(os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, "notes/guide/*.md")))
    return files


CONCORDANCE = "archive/README.md"
KEYED_RE = re.compile(r"\b([%s])(\d{1,3}[a-z]?) \[([0-9a-f]{4})\]" % PREFIXES)


def stamp():
    mapping = {}
    rekey = {}  # the key a rule had before this stamp -> its new "C7 [abcd]"
    for prefix, rel in RULE_FILES.items():
        if not os.path.exists(os.path.join(ROOT, rel)):
            continue
        rules = parse_rules(prefix)
        lines = _read(rel).split("\n")
        for n, (label, key, a, b, body) in enumerate(rules, 1):
            mapping[(prefix, label)] = str(n)
            rekey[(prefix, key)] = "%s%d [%s]" % (prefix, n, _key(body))
            lines[a] = "**%s%d [%s]. " % (prefix, n, _key(body)) + lines[a][RULE_RE.match(lines[a]).end():]
        _write(rel, "\n".join(lines))
    changed = {k: v for k, v in mapping.items() if k[1] != v}

    def rewrite(text, prefixes):
        def sub(m):
            new = changed.get((m.group(1), m.group(2)))
            return m.group(1) + new if (new and m.group(1) in prefixes) else m.group(0)
        return REF_RE.sub(sub, text)

    if changed:
        for rel in _governed_md():
            prefixes = GUIDE_PREFIXES if rel.startswith("notes/guide/") else PREFIXES
            text = _read(rel)
            new = rewrite(text, prefixes) if not rel.startswith("rules/") or rel not in RULE_FILES.values() else None
            if rel in RULE_FILES.values():
                # the rule lines were just written with new numbers; rewrite only the references in the text
                lines = text.split("\n")
                for i, line in enumerate(lines):
                    m = RULE_RE.match(line)
                    head, rest = (line[:m.end()], line[m.end():]) if m else ("", line)
                    lines[i] = head + rewrite(rest, prefixes)
                new = "\n".join(lines)
            if new != text:
                _write(rel, new)
        # the keys depend only on the normalized text, so they stand
    # the archive's concordance follows each rule to its new number and key
    if os.path.exists(os.path.join(ROOT, CONCORDANCE)):
        text = _read(CONCORDANCE)
        new = KEYED_RE.sub(lambda m: rekey.get((m.group(1), m.group(3)), m.group(0)), text)
        if new != text:
            _write(CONCORDANCE, new)
    c1 = _c1_text()
    for rel in glob.glob(os.path.join(ROOT, "rules/briefs/*.md")):
        rel = os.path.relpath(rel, ROOT)
        lines = _read(rel).split("\n")
        for i, line in enumerate(lines):
            m = QUOTE_RE.match(line)
            if m:
                lines[i] = m.group(1) + c1 + m.group(3)
        _write(rel, "\n".join(lines))
    print("stamped: %s; %d renumbered" % (
        ", ".join("%d %s rules" % (len(parse_rules(p)), p) for p in RULE_FILES), len(changed)))


def _c1_text():
    rules = parse_rules("C")
    body = rules[0][4]
    # "**C1 [k]. Title.** text" -> 'Title. text' (the bold closed after the title)
    return " ".join(body.replace("**", "").split())


def _map_and_limits():
    text = _read("rules/README.md")
    paths, limits = [], []
    section = None
    for line in text.split("\n"):
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        if not line.startswith("|") or line.startswith("|---"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if section == "The map":
            m = re.match(r"`([^`]+)`", cells[0])
            if m:
                paths.append(m.group(1))
        elif section == "Limits" and len(cells) >= 2:
            m = re.match(r"`([^`]+)`", cells[0])
            target = m.group(1) if m else cells[0]
            lim = {"warn": "warning" in cells[1]}
            for num, unit in re.findall(r"(\d+) (KB|items|questions|files)", cells[1]):
                lim[unit] = int(num)
            limits.append((target, lim))
    return paths, limits


def _files_under(d):
    out = []
    for p in glob.glob(os.path.join(ROOT, d, "**", "*"), recursive=True):
        if os.path.isfile(p):
            out.append(os.path.relpath(p, ROOT))
    return sorted(out)


def _hard_wraps(rel):
    """Lines that continue a paragraph or list item from the line above (a hard wrap)."""
    bad, fence, prev = [], False, ""
    for i, line in enumerate(_read(rel).split("\n"), 1):
        if line.startswith("```"):
            fence = not fence
            prev = ""
            continue
        if fence:
            continue
        starts_block = (not line.strip() or line.startswith(("#", "|", ">", "- ", "* ", "  ", "\t", "<"))
                        or re.match(r"\d+\. ", line) or RULE_RE.match(line))
        if prev.strip() and not starts_block and not prev.startswith(("#", "|", "<")):
            bad.append(i)
        prev = line
    return bad


# a heading "Assignment" that opens a form, in a file or in a string a script writes
FORM_RE = re.compile(r"(?m)#{1,3} Assignment(?=[ \t]*$|:| \(|\\n)")
FORM_DIRS = ["rules", "work", "tools", "notes/guide", ".claude"]
FORM_APART = ("rules/briefs/", "rules/owner-words/", "tools/bib/assign.py", "tools/runs/")   # and all outside FORM_DIRS


def _forms():
    out = []
    for d in FORM_DIRS:
        for f in _files_under(d):
            if f.endswith((".md", ".py", ".sh", ".txt")) and not f.startswith(FORM_APART) and FORM_RE.search(_read(f)):
                out.append(f)
    return out


def _dated(line, label):
    m = re.search(label + r":\s*(\d{4}-\d\d-\d\d)", line)
    return datetime.date.fromisoformat(m.group(1)) if m else None


def check():
    errors, warnings = [], []
    today = datetime.date.today()
    paths, limits = _map_and_limits()

    # the map
    present = [f for d in GOVERNED_DIRS for f in _files_under(d)]
    for f in present:
        if not any(fnmatch.fnmatch(f, p) for p in paths):
            errors.append("%s: not in the map (rules/README.md, \"The map\")" % f)
    for p in paths:
        if not any(ch in p for ch in "*?[") and not os.path.exists(os.path.join(ROOT, p)):
            errors.append("%s: in the map, but missing" % p)

    # the limits
    def size_kb(rel):
        return os.path.getsize(os.path.join(ROOT, rel)) / 1024.0

    for target, lim in limits:
        if target == "each role brief":
            files = [f for f in present if f.startswith("rules/briefs/")]
        elif target == "each guide":
            files = sorted(os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, "notes/guide/*.md")))
        elif target.endswith("/"):
            n = len([f for f in present if f.startswith(target)])
            if "files" in lim and n > lim["files"]:
                errors.append("%s: %d files, over the limit of %d" % (target, n, lim["files"]))
            continue
        else:
            files = [target]
        for f in files:
            if not os.path.exists(os.path.join(ROOT, f)):
                continue
            if "KB" in lim and size_kb(f) > lim["KB"]:
                msg = "%s: %.1f KB, over the limit of %d KB" % (f, size_kb(f), lim["KB"])
                (warnings if lim["warn"] else errors).append(msg)

    # rule numbers and keys
    labels = {}
    for prefix in RULE_FILES:
        rules = parse_rules(prefix)
        labels[prefix] = {r[0] for r in rules}
        for n, (label, key, a, b, body) in enumerate(rules, 1):
            if label != str(n) or key != _key(body):
                errors.append("%s:%d: %s%s [%s] is out of step (run ./bib rules stamp)" % (
                    RULE_FILES[prefix], a + 1, prefix, label, key))
    for rel in _governed_md():
        if not os.path.exists(os.path.join(ROOT, rel)):
            continue
        prefixes = GUIDE_PREFIXES if rel.startswith("notes/guide/") else PREFIXES
        for i, line in enumerate(_read(rel).split("\n"), 1):
            for m in REF_RE.finditer(line):
                if m.group(1) in prefixes and m.group(2) not in labels[m.group(1)]:
                    if rel.startswith("notes/guide/") and not re.search(r"\b[%s]\d" % GUIDE_PREFIXES, line):
                        continue
                    errors.append("%s:%d: %s%s names no rule" % (rel, i, m.group(1), m.group(2)))

    # a form for an assignment, kept anywhere but the role briefs and the one command that fills it (S12)
    for f in _forms():
        errors.append("%s: has a form for an assignment: ./bib assign writes every one (S12)" % f)

    # the quotation of C1
    c1 = _c1_text()
    for f in present:
        if f.startswith("rules/briefs/"):
            for i, line in enumerate(_read(f).split("\n"), 1):
                m = QUOTE_RE.match(line)
                if m and m.group(2) != c1:
                    errors.append("%s:%d: the quotation of C1 differs from the rule (run ./bib rules stamp)" % (f, i))

    # hard wraps
    for f in present + ["CLAUDE.md"]:
        if f.endswith(".md") and not f.startswith("rules/owner-words/"):
            for i in _hard_wraps(f):
                errors.append("%s:%d: a hard-wrapped line (one paragraph or list item is one line)" % (f, i))

    # the owner's words only grow
    for f in present:
        if f.startswith("rules/owner-words/"):
            old = subprocess.run(["git", "-C", ROOT, "show", "HEAD:" + f], capture_output=True, text=True)
            if old.returncode == 0 and not _read(f).startswith(old.stdout):
                errors.append("%s: changed other than by appending" % f)

    # the queue
    if os.path.exists(os.path.join(ROOT, "work/queue.md")):
        items = [ln for ln in _read("work/queue.md").split("\n") if ln.startswith("- **")]
        lim = dict(limits).get("work/queue.md", {})
        if "items" in lim and len(items) > lim["items"]:
            errors.append("work/queue.md: %d items, over the limit of %d" % (len(items), lim["items"]))
        for ln in items:
            name = re.match(r"- \*\*(.+?)\*\*", ln).group(1)
            d = _dated(ln, "Last worked")
            if not d:
                errors.append("work/queue.md: \"%s\" has no \"Last worked: YYYY-MM-DD\"" % name)
            elif (today - d).days > 21 and not (_dated(ln, "Kept") and (today - _dated(ln, "Kept")).days <= 60):
                warnings.append("work/queue.md: \"%s\" untouched since %s: take it up, or ask the owner" % (name, d))

    # the questions
    if os.path.exists(os.path.join(ROOT, "work/questions.md")):
        text = _read("work/questions.md")
        qs = re.split(r"(?m)^## ", text)[1:]
        lim = dict(limits).get("work/questions.md", {})
        if "questions" in lim and len(qs) > lim["questions"]:
            errors.append("work/questions.md: %d questions, over the limit of %d" % (len(qs), lim["questions"]))
        for q in qs:
            title = q.split("\n", 1)[0]
            d = _dated(q, "Asked")
            if not d:
                errors.append("work/questions.md: \"%s\" has no \"Asked: YYYY-MM-DD\"" % title)
            elif (today - d).days > 30:
                warnings.append("work/questions.md: \"%s\" asked %s: ask once more, then the default stands" % (title, d))

    # every request of the owner has its row: done? Y / N / part / other (asks.py)
    asks.ROOT = ROOT
    errors += asks.check()

    for w in warnings:
        print("warning: " + w)
    for e in errors:
        print("error: " + e)
    print("%d errors, %d warnings" % (len(errors), len(warnings)))
    return 1 if errors else 0


def find(key):
    for prefix in RULE_FILES:
        for label, k, a, b, body in parse_rules(prefix):
            if k == key:
                print("%s%s [%s], %s:%d, now:\n**%s%s [%s]. %s" % (prefix, label, k, RULE_FILES[prefix], a + 1, prefix, label, k, body))
                return 0
    log = subprocess.run(["git", "-C", ROOT, "log", "--format=%h %ad %s", "--date=short", "-S", "[%s]. " % key,
                          "--"] + list(RULE_FILES.values()), capture_output=True, text=True).stdout.strip()
    if not log:
        print("no rule has had the key %s" % key)
        return 1
    print("the key %s is not in the rules now; the commits that added or removed it:\n%s" % (key, log))
    h = log.split("\n")[-1].split()[0]
    for rel in RULE_FILES.values():
        old = subprocess.run(["git", "-C", ROOT, "show", "%s:%s" % (h, rel)], capture_output=True, text=True).stdout
        for line in old.split("\n"):
            if "[%s]. " % key in line:
                print("\nas it stood at %s (%s):\n%s" % (h, rel, line))
    return 0


def show(ref):
    m = re.match(r"([%s])(\w+)$" % PREFIXES, ref)
    if not m:
        print("show C7, L3, N1, T2 or S4")
        return 1
    for label, k, a, b, body in parse_rules(m.group(1)):
        if label == m.group(2):
            print("**%s%s [%s]. %s" % (m.group(1), label, k, body))
            return 0
    print("no rule %s" % ref)
    return 1


def main(argv):
    if not argv:
        return check()
    if argv[0] == "stamp":
        stamp()
        return check()
    if argv[0] == "find" and len(argv) == 2:
        return find(argv[1])
    if argv[0] == "show" and len(argv) == 2:
        return show(argv[1])
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
