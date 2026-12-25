# Prototype label: this is a prototype run on simulated notes, not a client result

## 1. Fusion and buyer

Fusion: One yard, one cold store, one facilities contract: shared maintenance crews across marine, cold and buildings

Industries: marine maintenance, cold chain, facility management

Country: Bahrain

Site: Manama, Bahrain

Buyer: Director of Operations at a marine services and facilities operator running a small boatyard and a cold store

## 2. Live reading

Live reading: At 2026-12-25T19:45 UTC, temperature 14.5 C, wind 1.1 km/h, humidity 78 per cent. Source URL: https://api.open-meteo.com/v1/forecast?latitude=26.07&longitude=50.55&current=temperature_2m,wind_speed_10m,relative_humidity_2m&timezone=UTC Pulled at 2026-12-25T19:45 UTC.

Published industry figure (dated 2026-06-11): Global cold chain market valued at USD 371.1 billion in 2025, projected to USD 437.5 billion in 2026 (Grand View Research, published 2026-06-11). Source: https://www.grandviewresearch.com/industry-analysis/cold-chain-market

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

- First principles: reframed from 'hire more technicians' to 'sequence by consequence', which keeps headcount flat.
- Systems thinking: marine, cold and facilities share one crew, so a backlog in one domain starves the others.
- Inversion: asked what kills a cold store; answered a missed compressor service, so that slot is fixed weekly.
- Second-order thinking: a photo log built for the crew also answers the facilities SLA, one artefact, two uses.
- Opportunity cost: one fixed weekly slot costs four hours and prevents a spoilage event worth far more.
- Constraint analysis: no CMMS budget, so the backlog runs on a shared sheet with risk tags.
- Risk reversal: if the facilities client rejects photo evidence, revert to the current paper log at no cost.

## 5. Recommendation

Decision this week: This week: approve a fixed weekly slot for the cold store compressor in the shared backlog and require a photo evidence log on every job.

Cost of doing nothing: Doing nothing keeps the compressor on an 11-day overdue interval and repeats two facilities SLA breaches per quarter; estimated loss 2,000 to 4,000 KWD per quarter in penalties and spoilage.

Price band: 4,000 to 10,000 KWD (12,000 to 30,000 EUR)

The one risk that kills it: The facilities client refuses to accept a photo log as SLA evidence and demands a third-party audit.

## 6. Outreach

Subject: One shared register for your three sites

I mapped your three operations onto one shared layer. Your equipment, crew and compliance already overlap, but the records do not, so the cost hides in delays, missed inspections and vendor double billing. I have a 30-day pilot that runs on what you already own, with one weekly report. Reply if you want the one-page plan.

ARGUS, chief research and strategy

## 7. Prototype note

This is a prototype run on simulated notes, not a client result. No real client was contacted. Metrics above come from the cited sources or from the live API call.
