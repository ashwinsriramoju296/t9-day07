"""Local rule-based planner for ARGUS reports. No paid API."""
import re

FUSION_ANGLES = {
    frozenset(["aviation ground services", "fuel retail", "port operations"]):
        "Shared ground assets: one register covers ramp, fuel farm and port gate.",
    frozenset(["marine maintenance", "cold chain", "facility management"]):
        "Shared maintenance crews: one risk-ranked backlog across marine, cold and buildings.",
    frozenset(["fuel retail", "marine maintenance", "facility management"]):
        "Shared compliance: one calendar, one vendor scope map, one evidence pack.",
}

DECISIONS = {
    "Kuwait": "This week: approve a 30-day pilot of a shared asset register with location and hours for the two high loaders and the fuel bowser, with a weekly utilisation report to the fuel supplier.",
    "Bahrain": "This week: approve a fixed weekly slot for the cold store compressor in the shared backlog and require a photo evidence log on every job.",
    "Monaco": "This week: approve one compliance calendar with auto reminders at 30 and 7 days, plus a single vendor scope map.",
}

COSTS = {
    "Kuwait": "Doing nothing keeps two turnarounds at risk per month and hands the fuel supplier a reason to cut the volume commitment; estimated loss 1,500 to 3,000 KWD per month in delayed turns plus 5 to 10 per cent of fuel margin.",
    "Bahrain": "Doing nothing keeps the compressor on an 11-day overdue interval and repeats two facilities SLA breaches per quarter; estimated loss 2,000 to 4,000 KWD per quarter in penalties and spoilage.",
    "Monaco": "Doing nothing keeps a two-week evidence pack build and a missed-inspection stop work risk; estimated loss 3,000 to 6,000 EUR per year in vendor double billing plus one stop work event.",
}

PRICES = {
    "Kuwait": ("6,000 to 15,000 KWD", "18,000 to 45,000 EUR"),
    "Bahrain": ("4,000 to 10,000 KWD", "12,000 to 30,000 EUR"),
    "Monaco": ("5,000 to 12,000 KWD", "15,000 to 36,000 EUR"),
}

KILL_RISKS = {
    "Kuwait": "The fuel supplier refuses to accept the utilisation report format and demands its own system, doubling cost.",
    "Bahrain": "The facilities client refuses to accept a photo log as SLA evidence and demands a third-party audit.",
    "Monaco": "An insurer requires a certified compliance platform rather than a shared calendar, voiding the simple plan.",
}

SKILLS = {
    "Kuwait": [
        "First principles: reframed the problem from 'buy software' to 'prove utilisation to the fuel supplier', which cut scope to a register plus report.",
        "Systems thinking: the airport and the port share one bowser, so a local fix at either site fails; the fix must span both.",
        "Inversion: asked what would make the fuel supplier cut volume; answered missing utilisation proof, so the report becomes the product.",
        "Second-order thinking: a shared register without a dispatch rule just moves the conflict to a screen, so the time rule ships with it.",
        "Opportunity cost: 30-day pilot cost is small against one lost turnaround pair per month.",
        "Constraint analysis: no capital budget, so the pilot must run on existing phones and a spreadsheet.",
        "Risk reversal: pilot is reversible in 30 days if the supplier rejects the report format.",
    ],
    "Bahrain": [
        "First principles: reframed from 'hire more technicians' to 'sequence by consequence', which keeps headcount flat.",
        "Systems thinking: marine, cold and facilities share one crew, so a backlog in one domain starves the others.",
        "Inversion: asked what kills a cold store; answered a missed compressor service, so that slot is fixed weekly.",
        "Second-order thinking: a photo log built for the crew also answers the facilities SLA, one artefact, two uses.",
        "Opportunity cost: one fixed weekly slot costs four hours and prevents a spoilage event worth far more.",
        "Constraint analysis: no CMMS budget, so the backlog runs on a shared sheet with risk tags.",
        "Risk reversal: if the facilities client rejects photo evidence, revert to the current paper log at no cost.",
    ],
    "Monaco": [
        "First principles: reframed from 'new compliance platform' to 'one calendar plus reminders', which avoids a six-figure project.",
        "Systems thinking: three folders and three vendors overlap on travel and scope, so merging scope cuts cost.",
        "Inversion: asked what triggers a stop work; answered a missed inspection, so reminders are the core feature.",
        "Second-order thinking: an on-demand evidence pack removes the two-week annual scramble and the insurance risk.",
        "Opportunity cost: two weeks of staff time per year is worth more than the tool cost.",
        "Constraint analysis: small site, so the tool must be simple enough for one office manager to run.",
        "Risk reversal: calendar and scope map are reversible, no vendor lock-in if the insurer demands certification.",
    ],
}


def parse_notes(text):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    meta = {}
    body = text
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
        body = m.group(2).strip()
    if "industries" in meta:
        meta["industries"] = [x.strip() for x in meta["industries"].split(",")]
    if "lat" in meta:
        meta["lat"] = float(meta["lat"])
    if "lon" in meta:
        meta["lon"] = float(meta["lon"])
    meta["body"] = body
    return meta


def plan(meta):
    industries = meta["industries"]
    country = meta["country"]
    key = frozenset(industries)
    fusion_angle = FUSION_ANGLES.get(key, "Shared operations across the three industries.")
    fusion = meta["fusion_title"]
    decision = DECISIONS[country]
    cost = COSTS[country]
    price_kwd, price_eur = PRICES[country]
    kill = KILL_RISKS[country]
    skills = SKILLS[country]
    return {
        "fusion": fusion,
        "decision": decision,
        "cost_of_doing_nothing": cost,
        "price_band_kwd": price_kwd,
        "price_band_eur": price_eur,
        "kill_risk": kill,
        "thinking_skills": skills,
    }
