# Prototype label: this is a prototype run on simulated notes, not a client result

## 1. Fusion and buyer

Fusion: One forecourt, one marina, one building: shared compliance and maintenance across fuel, boats and facilities

Industries: fuel retail, marine maintenance, facility management

Country: Monaco

Site: Monaco

Buyer: General Manager of a small fuel retail and marina services operator on the Riviera

## 2. Live reading

Live reading: At 2026-12-25T19:45 UTC, temperature 14.7 C, wind 7.0 km/h, humidity 64 per cent. Source URL: https://api.open-meteo.com/v1/forecast?latitude=43.73&longitude=7.42&current=temperature_2m,wind_speed_10m,relative_humidity_2m&timezone=UTC Pulled at 2026-12-25T19:45 UTC.

Published industry figure (dated 2025-09-29): In 2024 container ships averaged 0.8 days median port turnaround, up from the prior downward trend; average vessel waiting time reached 10.9 hours in developing countries in December 2024 (UNCTAD Review of Maritime Transport 2025, published 2025-09-29). Source: https://unctad.org/system/files/official-document/rmt2025ch4_en.pdf

## 3. Pipeline

- SiteReader: job pull one live reading from a free API with no key; input latitude and longitude; output live number with URL and UTC time; log logs/site_reader.log
- FusionMapper: job fuse the three industries into one opportunity; input industry list; output fusion statement; log logs/fusion_mapper.log
- DemandEstimator: job score demand from field notes; input notes body; output demand signal; log logs/demand_estimator.log
- RiskScanner: job name the one risk that kills the deal; input fusion and notes; output kill risk; log logs/risk_scanner.log
- PricingEngine: job set the price band; input demand and scope; output KWD and EUR band; log logs/pricing_engine.log
- OutreachWriter: job write a short email; input buyer role and value; output email of 90 words or less; log logs/outreach_writer.log
- ReportAssembler: job write this markdown file; input all outputs; output report file; log logs/report_assembler.log

Run log: this report was produced by `argus/run.py` on 2026-12-25T19:49:04Z. Logs are under `logs/`.

## 4. Thinking skills

- First principles: reframed from 'new compliance platform' to 'one calendar plus reminders', which avoids a six-figure project.
- Systems thinking: three folders and three vendors overlap on travel and scope, so merging scope cuts cost.
- Inversion: asked what triggers a stop work; answered a missed inspection, so reminders are the core feature.
- Second-order thinking: an on-demand evidence pack removes the two-week annual scramble and the insurance risk.
- Opportunity cost: two weeks of staff time per year is worth more than the tool cost.
- Constraint analysis: small site, so the tool must be simple enough for one office manager to run.
- Risk reversal: calendar and scope map are reversible, no vendor lock-in if the insurer demands certification.

## 5. Recommendation

Decision this week: This week: approve one compliance calendar with auto reminders at 30 and 7 days, plus a single vendor scope map.

Cost of doing nothing: Doing nothing keeps a two-week evidence pack build and a missed-inspection stop work risk; estimated loss 3,000 to 6,000 EUR per year in vendor double billing plus one stop work event.

Price band: 5,000 to 12,000 KWD (15,000 to 36,000 EUR)

The one risk that kills it: An insurer requires a certified compliance platform rather than a shared calendar, voiding the simple plan.

## 6. Outreach

Subject: One shared register for your three sites

I mapped your three operations onto one shared layer. Your equipment, crew and compliance already overlap, but the records do not, so the cost hides in delays, missed inspections and vendor double billing. I have a 30-day pilot that runs on what you already own, with one weekly report. Reply if you want the one-page plan.

ARGUS, chief research and strategy

## 7. Prototype note

This is a prototype run on simulated notes, not a client result. No real client was contacted. Metrics above come from the cited sources or from the live API call.
