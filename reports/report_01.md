# Prototype label: this is a prototype run on simulated notes, not a client result

## 1. Fusion and buyer

Fusion: One ramp, one fuel farm, one port gate: shared ground assets across aviation and maritime

Industries: aviation ground services, fuel retail, port operations

Country: Kuwait

Site: Kuwait City, Kuwait International Airport area

Buyer: Chief Operating Officer of a mid-size ground handling and fuel services operator at a Gulf hub airport

## 2. Live reading

Live reading: At 2026-12-25T19:45 UTC, temperature 8.9 C, wind 3.7 km/h, humidity 77 per cent. Source URL: https://api.open-meteo.com/v1/forecast?latitude=29.24&longitude=47.99&current=temperature_2m,wind_speed_10m,relative_humidity_2m&timezone=UTC Pulled at 2026-12-25T19:45 UTC.

Published industry figure (dated 2025-09-11): Ground handling generated USD 64 billion of turnover in 2023, about 7 per cent of the commercial aviation value chain, 1.1 million direct jobs (ICAO working paper, September 2025). Source: https://www.icao.int/sites/default/files/Meetings/a42/Documents/WP/wp_552_en.pdf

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

- First principles: reframed the problem from 'buy software' to 'prove utilisation to the fuel supplier', which cut scope to a register plus report.
- Systems thinking: the airport and the port share one bowser, so a local fix at either site fails; the fix must span both.
- Inversion: asked what would make the fuel supplier cut volume; answered missing utilisation proof, so the report becomes the product.
- Second-order thinking: a shared register without a dispatch rule just moves the conflict to a screen, so the time rule ships with it.
- Opportunity cost: 30-day pilot cost is small against one lost turnaround pair per month.
- Constraint analysis: no capital budget, so the pilot must run on existing phones and a spreadsheet.
- Risk reversal: pilot is reversible in 30 days if the supplier rejects the report format.

## 5. Recommendation

Decision this week: This week: approve a 30-day pilot of a shared asset register with location and hours for the two high loaders and the fuel bowser, with a weekly utilisation report to the fuel supplier.

Cost of doing nothing: Doing nothing keeps two turnarounds at risk per month and hands the fuel supplier a reason to cut the volume commitment; estimated loss 1,500 to 3,000 KWD per month in delayed turns plus 5 to 10 per cent of fuel margin.

Price band: 6,000 to 15,000 KWD (18,000 to 45,000 EUR)

The one risk that kills it: The fuel supplier refuses to accept the utilisation report format and demands its own system, doubling cost.

## 6. Outreach

Subject: One shared register for your three sites

I mapped your three operations onto one shared layer. Your equipment, crew and compliance already overlap, but the records do not, so the cost hides in delays, missed inspections and vendor double billing. I have a 30-day pilot that runs on what you already own, with one weekly report. Reply if you want the one-page plan.

ARGUS, chief research and strategy

## 7. Prototype note

This is a prototype run on simulated notes, not a client result. No real client was contacted. Metrics above come from the cited sources or from the live API call.
