import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from argus.planner import parse_notes, plan
from argus import agents, run


def test_parse_notes_fields():
    text = (ROOT / "notes" / "r1.md").read_text()
    meta = parse_notes(text)
    assert meta["id"] == "report_01"
    assert "aviation ground services" in meta["industries"]
    assert meta["country"] == "Kuwait"
    assert isinstance(meta["lat"], float)
    assert "body" in meta and len(meta["body"]) > 0


def test_plan_required_keys():
    for n in sorted((ROOT / "notes").glob("*.md")):
        meta = parse_notes(n.read_text())
        p = plan(meta)
        for key in ["fusion", "decision", "cost_of_doing_nothing",
                    "price_band_kwd", "price_band_eur", "kill_risk",
                    "thinking_skills"]:
            assert key in p, key
        assert len(p["thinking_skills"]) == 7


def test_three_reports_generated(tmp_path):
    reports_dir = tmp_path / "reports"
    reports_dir.mkdir()
    notes = sorted((ROOT / "notes").glob("*.md"))
    for nf in notes:
        run.run_one(nf, reports_dir, offline=True)
    files = sorted(reports_dir.glob("*.md"))
    assert len(files) == 3


def test_prototype_label_at_top():
    for f in sorted((ROOT / "reports").glob("*.md")):
        first = f.read_text().splitlines()[0]
        assert "prototype" in first.lower()


def test_live_reading_url_present():
    for f in sorted((ROOT / "reports").glob("*.md")):
        text = f.read_text()
        assert "Source URL: https://api.open-meteo.com" in text
        assert "Pulled at" in text and "UTC" in text


def test_agents_count_at_least_five():
    for f in sorted((ROOT / "reports").glob("*.md")):
        text = f.read_text()
        section = text.split("## 3. Pipeline")[1].split("## 4.")[0]
        agents_listed = [l for l in section.splitlines() if l.strip().startswith("- ")]
        assert len(agents_listed) >= 5


def test_thinking_skills_count():
    for f in sorted((ROOT / "reports").glob("*.md")):
        text = f.read_text()
        section = text.split("## 4. Thinking skills")[1].split("## 5.")[0]
        skills = [l for l in section.splitlines() if l.strip().startswith("- ")]
        assert len(skills) == 7


def test_outreach_word_count():
    for f in sorted((ROOT / "reports").glob("*.md")):
        text = f.read_text()
        section = text.split("## 6. Outreach")[1].split("## 7.")[0]
        body_lines = [l for l in section.splitlines()
                      if l.strip() and not l.strip().startswith("Subject:")]
        words = " ".join(body_lines).split()
        assert len(words) <= 90, (f, len(words))


def test_no_em_dashes():
    for f in sorted((ROOT / "reports").glob("*.md")):
        assert "\u2014" not in f.read_text()


def test_logs_created():
    assert (ROOT / "logs" / "site_reader.log").exists()
    content = (ROOT / "logs" / "site_reader.log").read_text()
    assert len(content) > 0
