"""tools/workflow/dupes_rules_apply.py: the proposal still applies to the rules as they stand."""
import os
import shutil
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "tools", "workflow"))
import dupes_rules_apply  # noqa: E402

FILES = ["rules/content.md", "rules/README.md", "rules/briefs/reader.md", "rules/briefs/auditor.md", "rules/briefs/merger.md",
         "notes/guide/changing.md"]


def test_applies_cleanly_and_says_unit(tmp_path):
    for f in FILES:
        os.makedirs(tmp_path / os.path.dirname(f), exist_ok=True)
        shutil.copy(os.path.join(ROOT, f), tmp_path / f)
    dupes_rules_apply.apply(str(tmp_path))
    content = (tmp_path / "rules/content.md").read_text()
    assert "**C7 [42d6]. Units and entries.**" in content and "**C7a [new]. Joining and splitting.**" in content
    assert "is an entry" not in content
    assert "- `part_of`:" in content and "unit_of" not in content
    assert "| `rules/content.md` | 36 KB |" in (tmp_path / "rules/README.md").read_text()
    reader = (tmp_path / "rules/briefs/reader.md").read_text()
    assert "Two acts in one entry" not in reader and "divided between them" not in reader
    assert "\n10. Taking a word" in reader and "\n11. " not in reader and "\n12. " not in reader
