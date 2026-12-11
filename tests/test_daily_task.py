import app


def test_missing_file(tmp_path, monkeypatch):
    monkeypatch.setattr(app, "DAILY_TASK_FILE", tmp_path / "nope.md")
    assert app.read_daily_task() == {"exists": False}


def test_parse(tmp_path, monkeypatch):
    f = tmp_path / "t.md"
    f.write_text("# Title\ndate: 2026-01-02\nline one\nline two\n")
    monkeypatch.setattr(app, "DAILY_TASK_FILE", f)
    monkeypatch.setattr(app, "DAILY_STATE_FILE", tmp_path / "state.json")
    r = app.read_daily_task()
    assert r["title"] == "Title" and r["date"] == "2026-01-02"
    assert r["body"] == "line one\nline two" and r["done"] is False
