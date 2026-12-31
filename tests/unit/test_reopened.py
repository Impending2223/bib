"""tools/bib/reopened.py: the pages a run's log shows opened once and not again (S11), as patch-check prints them."""
import json
import os

import pytest

from bib import reopened as R

A = " ".join(f"alpha{i}" for i in range(300))
B = " ".join(f"beta{i}" for i in range(300))
C = " ".join(f"gamma{i}" for i in range(300))


def log(*outs):
    return [json.dumps({"message": {"content": [{"type": "tool_result", "content": o}]}}) for o in outs]


def test_twice_and_once():
    docs = {"a": f"<p>{A}</p>", "b": B, "c": C, "short": "too short to test"}
    lines = log([{"type": "text", "text": A.replace(" ", "\n")}], B, "nothing", A) + ["not json", json.dumps({"message": None})]
    assert R.openings(lines, docs) == {"a": 2, "b": 1, "c": 0}


def test_the_command_itself_does_not_count():
    line = json.dumps({"message": {"content": [{"type": "tool_use", "input": {"command": A}}]}})
    assert R.openings([line], {"a": A}) == {"a": 0}


def test_line_numbers_do_not_matter():
    text = "\n".join(A.split())
    assert R.openings(log("\n".join(f"{i:6}\t{w}" for i, w in enumerate(A.split(), 1))), {"a": text}) == {"a": 1}


def test_a_page_image_and_a_pdf_page_count():
    def look(i, inp, **kw):
        return [json.dumps({"message": {"content": [{"type": "tool_use", "id": i, "input": inp}]}}),
                json.dumps({"message": {"content": [{"type": "tool_result", "tool_use_id": i, "content": [{"type": "image"}], **kw}]}})]
    lines = look("1", {"file_path": "/x/p-024.png"}) + look("2", {"file_path": "/x/book.pdf", "pages": "24-25"})
    assert R.openings(lines, {24: A, 25: B, 26: C}) == {24: 2, 25: 1, 26: 0}
    assert R.openings(look("1", {"file_path": "/x/p-024.png"}, is_error=True), {24: A}) == {24: 0}


def test_units(tmp_path):
    f = tmp_path / "t.txt"
    f.write_text("##### 1960-02-20 p. 1 (1 items)\n\n=== One\n甲乙\n##### 1960-02-20 p. 2 (1 items)\n\n=== Two\nshort\n")
    assert (R.units(str(f))[0], list(R.units(str(f))[1])) == ("item", ["p. 1 One", "p. 2 Two"])
    f.write_text(f"\n==== PDF p. 24 = printed p. 2 ====\n{A}\n==== PDF p. 25 | printed p. 3 (inferred) ====\n{B}\n")
    kind, us = R.units(str(f))
    assert kind == "page" and [(k, u.printed) for k, u in us.items()] == [(24, "2"), (25, "3")] and us[25].text.strip() == B
    f.write_text(f"{A}\f{B}")
    assert list(R.units(str(f))[1]) == [1, 2]
    bar = "=" * 100
    f.write_text(f"{bar}\nfrus:v/d1 | FRUS 1961–63, V, doc. 1 | 1961-01-01 | x\nentries: none\n\n{A}\n{bar}\nfrus:v/d2 | FRUS, V, doc. 2 | x\ne\n\n{B}\n")
    kind, us = R.units(str(f))
    assert kind == "doc" and us["frus:v/d1"].label == "FRUS 1961–63, V, doc. 1" and us["frus:v/d2"].text.strip() == B


def test_cited_takes_pages_not_numbers_of_notes_and_documents():
    ops = [{"add": {"entry": {"id": "cal.1967.x", "c": "On page 77.", "n": "[[w.b]], II, no. 32, 101–02 n.7, 110."}}},
           {"add": {"entry": {"id": "cal.1967.y", "n": "[[w.other]], 55."}}},
           {"cite": {"id": "cal.1967.z", "cite": "[[w.b]], 200"}}]
    assert R.cited(ops, "w.b") == {"101", "102", "110", "200"}


@pytest.fixture
def run(tmp_path, monkeypatch):
    d = tmp_path / "readers"
    (d / "sheets").mkdir(parents=True)
    (d / "work" / "b-1").mkdir(parents=True)
    copy = d / "text.txt"
    copy.write_text("".join(f"\n==== PDF p. {p} ====\n{t}\n" for p, t in ((24, A), (25, B), (26, C))))
    monkeypatch.setenv("BIB_READERS_DIR", str(d))
    monkeypatch.setenv("BIB_AGENT_LOGS", str(tmp_path / "logs"))
    (tmp_path / "logs" / "s" / "subagents").mkdir(parents=True)

    def go(copy_, pages, ops, *outs):
        (d / "sheets" / "b-1.md").write_text(f"# Reader\n\n- Tree: `x`\n- Sources: `w.b`; copy `{copy_}`; {pages}\n- Patch: `p`\n")
        first = json.dumps({"message": {"content": f"Read {d}/sheets/b-1.md whole, and do what it says."}})
        if outs:
            (tmp_path / "logs" / "s" / "subagents" / "agent-1.jsonl").write_text("\n".join([first] + log(*outs)))
        return "\n".join(R.lines(str(tmp_path / "tree"), "inbox/2027-01-02-b-1-sonnet.yaml", ops))
    go.copy, go.work = str(copy), d / "work" / "b-1"
    return go


OPS = [{"add": {"entry": {"id": "cal.1967.x", "n": "[[w.b]], 2–3."}}}]


def test_the_line_names_cited_pages_opened_once(run):
    assert run(run.copy, "PDF 24–26, printed pages 22 less", OPS, A, B, C, A).endswith("w.b: p. 3")      # 4 is not cited
    assert run(run.copy, "PDF 24–26, printed pages 22 less", OPS, A + B, A, B) == ""
    assert run(run.copy, "PDF 24–26", OPS, A, B, C, A).endswith("w.b: PDF p. 25–26, cited or not")


def test_a_copy_the_reader_fetched_is_found_in_its_folder(run):
    drive = "1AbCdEfGhIjKlMnOpQrStUvWxYz"
    assert "no copy here" in run(drive, "whole", OPS, A)
    os.replace(run.copy, run.work / "book.txt")
    assert run(drive, "PDF 24–26, printed pages 22 less", OPS, A, B, B).endswith("w.b: p. 2")


def test_no_log_and_no_sheet(run, tmp_path):
    assert run(run.copy, "whole", OPS).startswith("no log of the run b-1")
    assert R.lines(str(tmp_path), "inbox/2027-01-02-other-sonnet.yaml", OPS) == []


def test_the_images_of_a_scan(run, monkeypatch):
    monkeypatch.setattr(R, "scan", lambda pdf: True)
    (run.work / "copy.pdf").write_text("")
    os.replace(run.copy, run.work / "text.txt")
    look = lambda i, name: [json.dumps({"message": {"content": [{"type": "tool_use", "id": i, "input": {"file_path": name}}]}}),
                            json.dumps({"message": {"content": [{"type": "tool_result", "tool_use_id": i, "content": [{"type": "image"}]}]}})]
    real = R.logs
    monkeypatch.setattr(R, "logs", lambda name: real(name) + look("9", "/w/p-24.png"))
    drive = "1AbCdEfGhIjKlMnOpQrStUvWxYz"
    out = run(drive, "PDF 24–26, printed pages 22 less", OPS, A, B, B)
    assert "not-reopened" not in out and out.endswith("w.b: p. 3") and "[image-not-seen]" in out
    assert run(drive, "PDF 24–26", OPS, A, B, B).endswith("w.b: PDF p. 25, cited or not")
    monkeypatch.setattr(R, "scan", lambda pdf: False)
    assert run(drive, "PDF 24–26, printed pages 22 less", OPS, A, B, B) == ""


def test_a_scan_is_known_by_its_images(tmp_path):
    image = pytest.importorskip("PIL.Image")
    pages = [image.new("L", (816, 1056), 200 + i) for i in range(5)]
    pages[0].save(tmp_path / "s.pdf", save_all=True, append_images=pages[1:], resolution=96)
    assert R.scan(str(tmp_path / "s.pdf"))
    (tmp_path / "no.pdf").write_text("not a PDF")
    assert not R.scan(str(tmp_path / "no.pdf"))
