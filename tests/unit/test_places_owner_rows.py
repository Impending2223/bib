import yaml

from tools.places import add_rows_owner as rows


def test_adds_in_order_sets_regions_once(tmp_path, monkeypatch):
    keys = sorted(set(rows.REGIONS) | {"bali", "nam-tha", "saarland", "senayan", "zurich"})
    f = tmp_path / "places.yaml"
    text = "# head\n" + "".join(f"- key: {k}\n  name: X {k}\n  zone: Asia/Makassar\n" for k in keys)
    f.write_text(text, encoding="utf-8")
    monkeypatch.setattr(rows, "PATH", str(f))
    rows.main()
    once = f.read_text(encoding="utf-8")
    got = {r["key"]: r for r in yaml.safe_load(once)}
    assert once.startswith("# head\n- key: abadan\n")
    assert got["bandung"]["region"] == "west-java" and got["west-java"]["kind"] == "region"
    assert got["senayan"]["zone"] == "Asia/Jakarta" and got["zurich"]["zone"] == "Asia/Makassar"
    assert [x["key"] for x in got["teluk-betung"]["region"]] == ["south-sumatra", "lampung"]
    rows.main()
    assert f.read_text(encoding="utf-8") == once
