"""tools/works/zh_pinyin_check.py: the reader's pinyin against the characters."""
import importlib.util
import os

import pytest

pytest.importorskip("pypinyin")
P = os.path.join(os.path.dirname(__file__), "..", "..", "tools", "works", "zh_pinyin_check.py")
spec = importlib.util.spec_from_file_location("zh_pinyin_check", P)
Z = importlib.util.module_from_spec(spec)
spec.loader.exec_module(Z)


@pytest.mark.parametrize("latin,zh,at", [
    ("Guanyu anlao fenpei tigang", "关于按劳分配提纲", None),
    ("Guanyu anlao fenpei", "关于按劳分配提纲", 6),                     # the end left out
    ("Shengchan ziji", "生產自救", 3),                                 # a wrong reading
    ("Funü lüxing", "婦女旅行", None),
    ("Funu luxing", "婦女旅行", None),
    ("Bao'an xian yinhang", "寶安縣銀行", None),
    ("Zhu *Shijie zhishi* chuangkan sanshi zhounian", "祝〈世界知识〉创刊30周年", None),
    ("Yinhang jia", "银行", 2),                                        # letters left over
])
def test_parts_at(latin, zh, at):
    assert Z.parts_at(latin, zh) == at


def test_a_patch(tmp_path, capsys):
    f = tmp_path / "p.yaml"
    f.write_text("""by: x
ops:
- edit: {id: cal.a, base: '0', set: {n: 'To check: "Shengchan ziji" 生產自救 ("Self-help"), "Shuiku (taolun gao)" 水庫(討論稿) ("Draft"), *Bainian chao* 百年潮 1999 (3), "Outline on labor" 关于按劳分配提纲.'}}
""", encoding="utf-8")
    assert Z.main([str(f)]) == 1
    out = capsys.readouterr().out
    assert "cal.a\tShengchan ziji" in out and out.endswith("3 titles, 1 to look at\n")
