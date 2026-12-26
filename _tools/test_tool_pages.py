"""python3 -m pytest _tools: the title, the answer and the day of the tool pages follow the data."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).with_name("tool_pages.py")


def both(text):
    return {"zh": text, "en": text}


def make(site, stars=10, what="It runs.", tools=4):
    data = site / "data"
    shutil.rmtree(data, ignore_errors=True)
    (data / "tools").mkdir(parents=True)
    (site / "_tools").mkdir(exist_ok=True)
    shutil.copy(SCRIPT, site / "_tools")
    (data / "categories.json").write_text(json.dumps({"runners": {
        "title": both("Runners"), "intro": both("Why."), "groups": [], "answer": both("To run, use T1."),
        "search": {"zh": "用哪个", "en": "Tools that run", "names": ["T1"]}, "columns": [{"key": "fast", **both("Fast?")}]}}))
    (data / "stats.json").write_text(json.dumps({f"t{n}": {"stars": stars * n, "license": "MIT", "archived": False, "pushed": "2026-01-01",
                                                         "read": "2026-01-02"} for n in range(tools)}))
    for lang in ("zh", "en"):
        (data / f"intro.{lang}.md").write_text("# {tools}\n\nWords:\n\n- **a**: b")
    for n in range(tools):
        (data / f"tools/t{n}.json").write_text(json.dumps({
            "name": f"T{n}", "category": "runners", "url": "https://t.example", "what": both(what), "differs": [], "agent_use": None, "price": None,
            "licence": None, "systems": None, "columns": {"fast": both("Very fast") if n == 1 else None}}))
    subprocess.run([sys.executable, str(site / "_tools/tool_pages.py"), str(data)], check=True)
    return json.loads((site / "tools/runners.json").read_text())


def backdate(site):
    path = site / "tools/runners.json"
    path.write_text(json.dumps({**json.loads(path.read_text()), "updated": "2026-01-03"}))


def test_title_answer_and_columns_are_on_every_kind_of_page(tmp_path):
    data = make(tmp_path)
    assert data["title"]["en"] == "Tools that run: T1, T3 and 2 more compared"
    assert data["title"]["zh"] == "用哪个：T1、T3 等 4 个对比"
    for page in ("tools/runners.html", "tools/runners.txt"):
        text = (tmp_path / page).read_text()
        assert data["title"]["en"] in text and "Very fast" in text and "Not stated" in text
        assert text.index("To run, use T1.") < text.index("Why.")


def test_the_day_changes_with_the_content_and_not_with_the_stars(tmp_path):
    make(tmp_path)
    backdate(tmp_path)
    assert make(tmp_path, stars=20)["updated"] == "2026-01-03"
    assert "Updated 2026-01-03" in (tmp_path / "tools/runners.html").read_text()
    assert make(tmp_path, what="It runs well.")["updated"] > "2026-01-03"
    backdate(tmp_path)
    assert make(tmp_path, what="It runs well.", tools=5)["updated"] > "2026-01-03"
