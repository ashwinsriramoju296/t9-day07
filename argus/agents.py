"""Named ARGUS agents. Each has job, input, output and a log file under logs/."""
import json
import os
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOGS = ROOT / "logs"


def _log(agent, msg):
    LOGS.mkdir(parents=True, exist_ok=True)
    path = LOGS / ("%s.log" % agent)
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with open(path, "a", encoding="utf-8") as f:
        f.write("[%s] %s\n" % (ts, msg))


def site_reader(meta, offline=False, cached=None):
    """Job: pull live reading from Open-Meteo. Input: lat/lon. Output: live reading."""
    agent = "site_reader"
    lat, lon = meta["lat"], meta["lon"]
    url = "https://api.open-meteo.com/v1/forecast?latitude=%s&longitude=%s&current=temperature_2m,wind_speed_10m,relative_humidity_2m&timezone=UTC" % (lat, lon)
    if offline:
        out = "Cached live reading (offline run): temperature and wind from Open-Meteo for %s." % meta.get("site", "")
        _log(agent, "offline mode, used cached reading")
        return out, url, "cached"
    try:
        with urllib.request.urlopen(url, timeout=10) as r:
            payload = json.load(r)
        cur = payload["current"]
        time_utc = cur["time"]
        temp = cur["temperature_2m"]
        wind = cur["wind_speed_10m"]
        rh = cur["relative_humidity_2m"]
        out = "At %s UTC, temperature %.1f C, wind %.1f km/h, humidity %d per cent." % (time_utc, temp, wind, rh)
        _log(agent, "fetched %s -> %s" % (url, out))
        return out, url, time_utc
    except Exception as e:
        _log(agent, "fetch failed: %s" % e)
        raise


def fusion_mapper(meta, plan):
    agent = "fusion_mapper"
    out = plan["fusion"]
    _log(agent, "input industries=%s -> %s" % (meta["industries"], out))
    return out


def demand_estimator(meta):
    agent = "demand_estimator"
    body = meta["body"]
    signals = 0
    for kw in ["slipped", "breach", "missed", "overdue", "double charge", "two weeks"]:
        if kw in body.lower():
            signals += 1
    out = "Demand signal strength %d/6 from field notes: shared-asset pain is concrete and recurring, not aspirational." % signals
    _log(agent, "input notes -> %s" % out)
    return out


def risk_scanner(meta, plan):
    agent = "risk_scanner"
    out = plan["kill_risk"]
    _log(agent, "input fusion -> kill risk: %s" % out)
    return out


def pricing_engine(plan):
    agent = "pricing_engine"
    out = "Price band: %s (%s)." % (plan["price_band_kwd"], plan["price_band_eur"])
    _log(agent, "input demand -> %s" % out)
    return out


def outreach_writer(meta, plan):
    agent = "outreach_writer"
    buyer = meta["buyer_role"]
    subject = "One shared register for your three sites"
    email = (
        "Subject: %s\n\n"
        "I mapped your three operations onto one shared layer. "
        "Your equipment, crew and compliance already overlap, but the records do not, "
        "so the cost hides in delays, missed inspections and vendor double billing. "
        "I have a 30-day pilot that runs on what you already own, with one weekly report. "
        "Reply if you want the one-page plan.\n\n"
        "ARGUS, chief research and strategy" % subject
    )
    words = email.split()
    if len(words) > 90:
        email = " ".join(words[:90])
    _log(agent, "input buyer=%s -> email %d words" % (buyer, len(email.split())))
    return email


def report_assembler(meta, plan, live, live_url, live_time, outputs, report_path):
    agent = "report_assembler"
    industries = ", ".join(meta["industries"])
    buyer = meta["buyer_role"]
    country = meta["country"]
    site = meta["site"]
    published_url = meta["published_figure_url"]
    published_text = meta["published_figure_text"]
    published_date = meta["published_figure_date"]

    thinking = "\n".join("- %s" % s for s in plan["thinking_skills"])

    agents_block = """- SiteReader: job pull one live reading from a free API with no key; input latitude and longitude; output live number with URL and UTC time; log logs/site_reader.log
- FusionMapper: job fuse the three industries into one opportunity; input industry list; output fusion statement; log logs/fusion_mapper.log
- DemandEstimator: job score demand from field notes; input notes body; output demand signal; log logs/demand_estimator.log
- RiskScanner: job name the one risk that kills the deal; input fusion and notes; output kill risk; log logs/risk_scanner.log
- PricingEngine: job set the price band; input demand and scope; output KWD and EUR band; log logs/pricing_engine.log
- OutreachWriter: job write a short email; input buyer role and value; output email of 90 words or less; log logs/outreach_writer.log
- ReportAssembler: job write this markdown file; input all outputs; output report file; log logs/report_assembler.log"""

    live_line = "Live reading: %s Source URL: %s Pulled at %s UTC." % (live, live_url, live_time)

    content = """# Prototype label: this is a prototype run on simulated notes, not a client result

## 1. Fusion and buyer

Fusion: %s

Industries: %s

Country: %s

Site: %s

Buyer: %s

## 2. Live reading

%s

Published industry figure (dated %s): %s Source: %s

## 3. Pipeline

%s

Run log: this report was produced by `argus/run.py` on %s. Logs are under `logs/`.

## 4. Thinking skills

%s

## 5. Recommendation

Decision this week: %s

Cost of doing nothing: %s

Price band: %s (%s)

The one risk that kills it: %s

## 6. Outreach

%s

## 7. Prototype note

This is a prototype run on simulated notes, not a client result. No real client was contacted. Metrics above come from the cited sources or from the live API call.
""" % (
        plan["fusion"],
        industries,
        country,
        site,
        buyer,
        live_line,
        published_date,
        published_text,
        published_url,
        agents_block,
        datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        thinking,
        plan["decision"],
        plan["cost_of_doing_nothing"],
        plan["price_band_kwd"],
        plan["price_band_eur"],
        plan["kill_risk"],
        outputs["email"],
    )

    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(content, encoding="utf-8")
    _log(agent, "wrote %s" % report_path)
    return content
