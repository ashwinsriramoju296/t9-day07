#!/usr/bin/env python3
"""ARGUS runner: builds three reports from local notes files using a local rule-based planner."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from argus.planner import parse_notes, plan
from argus import agents


def discover_notes(notes_dir):
    return sorted(Path(notes_dir).glob("*.md"))


def run_one(notes_path, reports_dir, offline=False, cached=None):
    text = notes_path.read_text(encoding="utf-8")
    meta = parse_notes(text)
    p = plan(meta)
    live, live_url, live_time = agents.site_reader(meta, offline=offline, cached=cached)
    agents.fusion_mapper(meta, p)
    agents.demand_estimator(meta)
    agents.risk_scanner(meta, p)
    agents.pricing_engine(p)
    email = agents.outreach_writer(meta, p)
    outputs = {"email": email}
    report_path = Path(reports_dir) / ("%s.md" % meta["id"])
    agents.report_assembler(meta, p, live, live_url, live_time, outputs, report_path)
    print("wrote %s" % report_path)
    return report_path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--notes-dir", default=str(ROOT / "notes"))
    ap.add_argument("--reports-dir", default=str(ROOT / "reports"))
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--cached-live", default=None, help="JSON file with cached live readings")
    args = ap.parse_args()

    cached = None
    if args.cached_live:
        cached = json.loads(Path(args.cached_live).read_text())

    Path(args.reports_dir).mkdir(parents=True, exist_ok=True)
    (ROOT / "logs").mkdir(parents=True, exist_ok=True)

    notes_files = discover_notes(args.notes_dir)
    if not notes_files:
        print("no notes found in %s" % args.notes_dir)
        sys.exit(1)

    for nf in notes_files:
        run_one(nf, args.reports_dir, offline=args.offline, cached=cached)

    print("done: %d reports" % len(notes_files))


if __name__ == "__main__":
    main()
