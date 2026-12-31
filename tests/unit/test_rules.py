"""./bib rules (tools/bib/rules.py): numbers, keys, references, the C1 quotation, the map and the limits."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from bib import rules  # noqa: E402
import pytest  # noqa: E402


@pytest.fixture(autouse=True)
def _keep_root():
    root = rules.ROOT
    yield
    rules.ROOT = root

README = """# Map

## The map

| Path | What |
|---|---|
| `rules/README.md` | this |
| `rules/content.md` | rules |
| `rules/running.md` | rules |
| `rules/briefs/reader.md` | brief |
| `work/queue.md` | queue |

## Limits

| File | Limit |
|---|---|
| `rules/content.md` | 32 KB |
| `work/queue.md` | 2 items, 16 KB |
"""

CONTENT = """# Content

**C1 [new]. First.** Only these rules. See C2a and C2.

**C2a [new]. Inserted.** A new rule, before C2.

**C2 [new]. Second.** Points back to C1.
"""


def _tree(tmp_path, content=CONTENT, queue="- **a**: x. Last worked: 2026-12-16.\n"):
    for rel, text in {"rules/README.md": README, "rules/content.md": content,
                      "rules/running.md": "# Running\n\n**S1 [new]. One.** See C2.\n",
                      "rules/briefs/reader.md": '# Reader\n\n**Rule C1 of `rules/content.md`, whole:** "old"\n',
                      "work/queue.md": "# Queue\n\n" + queue, "CLAUDE.md": "# Start\n\nSee C2a.\n"}.items():
        p = tmp_path / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
    rules.ROOT = str(tmp_path)


def test_stamp_renumbers_and_rewrites_references(tmp_path, capsys):
    _tree(tmp_path)
    rules.stamp()
    text = (tmp_path / "rules/content.md").read_text()
    labels = [r[0] for r in rules.parse_rules("C")]
    assert labels == ["1", "2", "3"]
    assert "See C2 and C3." in text            # C2a became C2, C2 became C3
    assert "Points back to C1." in text
    assert "See C3." in (tmp_path / "rules/running.md").read_text()
    assert "See C2." in (tmp_path / "CLAUDE.md").read_text()
    assert 'whole:** "First. Only these rules. See C2 and C3."' in (tmp_path / "rules/briefs/reader.md").read_text()
    assert rules.check() == 0


def test_key_does_not_change_when_other_rules_move(tmp_path, capsys):
    _tree(tmp_path)
    rules.stamp()
    before = {r[4].split(".")[0]: r[1] for r in rules.parse_rules("C")}
    _tree(tmp_path, CONTENT.replace("**C2a [new]. Inserted.** A new rule, before C2.\n\n", ""))
    rules.stamp()
    after = {r[4].split(".")[0]: r[1] for r in rules.parse_rules("C")}
    assert after["Second"] == before["Second"]


def test_check_catches_unmapped_files_limits_and_stale_keys(tmp_path, capsys):
    _tree(tmp_path, queue="- **a**: x.\n- **b**: y. Last worked: 2026-12-16.\n- **c**: z. Last worked: 2026-12-16.\n")
    rules.stamp()
    (tmp_path / "work/notes.md").write_text("# stray\n")
    p = tmp_path / "rules/content.md"
    p.write_text(p.read_text().replace("Second.", "Second, changed."))
    assert rules.check() == 1
    out = capsys.readouterr().out
    assert "work/notes.md: not in the map" in out
    assert "3 items, over the limit of 2" in out
    assert "has no \"Last worked" in out
    assert "out of step" in out


def test_hard_wrap_is_found(tmp_path, capsys):
    _tree(tmp_path)
    rules.stamp()
    (tmp_path / "work/queue.md").write_text("# Queue\n\nA paragraph cut\nby a hard wrap.\n")
    assert rules.check() == 1
    assert "hard-wrapped" in capsys.readouterr().out


def test_stamp_follows_each_rule_in_the_concordance(tmp_path, capsys):
    _tree(tmp_path)
    rules.stamp()
    old = {r[4].split(".")[0]: r[1] for r in rules.parse_rules("C")}
    (tmp_path / "archive").mkdir()
    (tmp_path / "archive/README.md").write_text("| R2 | C3 [%s] |\n| R1 | C1 [%s] |\n" % (old["Second"], old["First"]))
    # Second's text changes and the inserted rule goes: Second becomes C2 with a new key
    content = (tmp_path / "rules/content.md").read_text()
    content = content.replace("Points back to C1.", "Points back to C1 now.")
    content = "\n".join(l for l in content.split("\n") if "Inserted" not in l)
    (tmp_path / "rules/content.md").write_text(content)
    rules.stamp()
    new = {r[4].split(".")[0]: r[1] for r in rules.parse_rules("C")}
    assert new["Second"] != old["Second"]
    text = (tmp_path / "archive/README.md").read_text()
    assert "| R2 | C2 [%s] |" % new["Second"] in text
    assert "| R1 | C1 [%s] |" % old["First"] in text or "| R1 | C1 [%s] |" % new["First"] in text


def test_languages_rules_are_stamped_and_their_references_rewritten(tmp_path, capsys):
    _tree(tmp_path, CONTENT.replace("Points back to C1.", "Points back to C1; names: L2."))
    (tmp_path / "rules/README.md").write_text(README.replace(
        "| `rules/running.md` | rules |", "| `rules/running.md` | rules |\n| `rules/languages.md` | rules |"))
    (tmp_path / "rules/languages.md").write_text(
        "# Languages\n\n**L1 [new]. Every reader.** See L2 and C1.\n\n**L1a [new]. Chinese.** Pinyin.\n\n"
        "**L2 [new]. Russian.** The table.\n")
    (tmp_path / "notes/guide").mkdir(parents=True)
    (tmp_path / "notes/guide/entries.md").write_text("# Entries\n\nRussian (L2, C2).\n")
    rules.stamp()
    assert [r[0] for r in rules.parse_rules("L")] == ["1", "2", "3"]
    assert "See L3 and C1." in (tmp_path / "rules/languages.md").read_text()
    assert "names: L3." in (tmp_path / "rules/content.md").read_text()
    assert "Russian (L3, C3)." in (tmp_path / "notes/guide/entries.md").read_text()
    assert "L rules" in capsys.readouterr().out
    assert rules.check() == 0
    (tmp_path / "notes/guide/entries.md").write_text("# Entries\n\nRussian (L9).\n")
    assert rules.check() == 1
    assert "L9 names no rule" in capsys.readouterr().out
    assert rules.show("L2") == 0


def test_no_languages_file_means_no_l_rules(tmp_path, capsys):
    _tree(tmp_path)
    rules.stamp()
    assert rules.parse_rules("L") == []
    assert rules.check() == 0


def test_newspapers_and_territory_rules_are_stamped_and_checked(tmp_path, capsys):
    _tree(tmp_path, CONTENT.replace("Points back to C1.", "Points back to C1; papers: N1; places: T1."))
    (tmp_path / "rules/README.md").write_text(README.replace(
        "| `rules/running.md` | rules |",
        "| `rules/running.md` | rules |\n| `rules/newspapers.md` | rules |\n| `rules/territory.md` | rules |"))
    (tmp_path / "rules/newspapers.md").write_text("# Papers\n\n**N1a [new]. New.** x.\n\n**N1 [new]. Cut.** See T1.\n")
    (tmp_path / "rules/territory.md").write_text("# Places\n\n**T1 [new]. Sovereign.** See C1.\n")
    (tmp_path / "notes/guide").mkdir(parents=True)
    (tmp_path / "notes/guide/places.md").write_text("# Places\n\nParents (T1); a cut item (N1); table T12.1.\n")
    rules.stamp()
    assert "papers: N2; places: T1." in (tmp_path / "rules/content.md").read_text()
    assert "(N2); table T12.1." in (tmp_path / "notes/guide/places.md").read_text()
    assert rules.check() == 0
    (tmp_path / "notes/guide/places.md").write_text("# Places\n\nParents (T7).\n")
    assert rules.check() == 1
    assert "T7 names no rule" in capsys.readouterr().out


def test_a_form_kept_elsewhere_is_an_error(tmp_path, capsys):
    _tree(tmp_path)
    rules.stamp()
    form = "## " + "Assignment (filled in by the session)\n\n- Sources: x\n"
    for rel in ("tools/x/mine.py", "notes/guide/g.md", "rules/briefs/reader.md", "tools/bib/assign.py", "archive/old.md",
                "tools/runs/r.md", "tools/x/reads.py"):
        p = tmp_path / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        had = p.read_text() if p.exists() else ""
        p.write_text(had + ('t = p.split("## " "Assignment")\n' if rel.endswith("reads.py") else form))
    capsys.readouterr()
    assert rules.check() == 1
    errs = [ln for ln in capsys.readouterr().out.split("\n") if "has a form for an assignment" in ln]
    assert [e.split(": ")[1] for e in errs] == ["tools/x/mine.py", "notes/guide/g.md"]
