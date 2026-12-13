"""Generate 500 fictional safety reports for SafePulse AI (educational only).

Run from the repository root: python scripts/generate_data.py
No third-party libraries or patient data are required. The sample distributions
are arbitrary: they do not represent real drug risks or incidence.
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

rng = random.Random(42)
N = 500
ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "data" / "synthetic_adverse_events.csv"
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

EVENTS = [
    "Nausea", "Vomiting", "Diarrhea", "Constipation", "Abdominal pain",
    "Dehydration", "Hypoglycemia", "Suspected pancreatitis",
    "Gallbladder disorder", "Acute kidney injury", "Hypersensitivity"
]
PRODUCTS = ["Investigational GLP-1 A", "Investigational GLP-1 B"]
REPORTERS = ["Healthcare professional", "Patient", "Caregiver"]
OUTCOMES = ["Recovered", "Recovering", "Not recovered", "Unknown"]
FIELDS = [
    "case_id", "report_received_date", "event_onset_date", "age",
    "sex", "suspect_product", "indication", "adverse_event",
    "severity", "reported_seriousness", "seriousness_criterion",
    "outcome", "reporter_type", "concomitant_medication", "narrative",
    "review_status", "synthetic_data"
]

rows = []
for i in range(1, N + 1):
    event = rng.choice(EVENTS)
    product = rng.choice(PRODUCTS)
    age = rng.randint(21, 79)
    sex = rng.choice(["Female", "Male", "Not reported"])
    received = date(2026, 1, 1) + timedelta(days=rng.randrange(335))
    onset = received - timedelta(days=rng.randrange(1, 31))
    severity = rng.choice(["Mild", "Moderate", "Severe", "Not reported"])
    # Educational fixture: the reporter's classification is generated
    # independently of symptom intensity and keyword matching.
    seriousness = rng.choices(
        ["Serious", "Non-serious", "Unknown"], weights=[20, 70, 10]
    )[0]
    criterion = "Hospitalization reported" if seriousness == "Serious" else (
        "Not reported" if seriousness == "Unknown" else "None reported"
    )
    outcome = rng.choice(OUTCOMES)
    outcome_phrase = {
        "Recovered": "The report states that the patient recovered.",
        "Recovering": "The report states that the patient is recovering.",
        "Not recovered": "The report states that the event has not resolved.",
        "Unknown": "The outcome was not reported."
    }[outcome]
    narrative = (
        f"A fictional patient using {product} for obesity reported "
        f"{event.lower()}. "
        + ("Hospitalization was reported. " if seriousness == "Serious" else
           "Seriousness was not documented. " if seriousness == "Unknown" else
           "No serious outcome was reported. ")
        + outcome_phrase
        + " Causality has not been assessed."
    )
    row = {
        "case_id": f"SP-{i:04d}",
        "report_received_date": received.isoformat(),
        "event_onset_date": onset.isoformat(),
        "age": age,
        "sex": sex,
        "suspect_product": product,
        "indication": "Obesity / metabolic treatment",
        "adverse_event": event,
        "severity": severity,
        "reported_seriousness": seriousness,
        "seriousness_criterion": criterion,
        "outcome": outcome,
        "reporter_type": rng.choice(REPORTERS),
        "concomitant_medication": rng.choice(
            ["None reported", "Medication X (fictional)", "Not reported"]
        ),
        "narrative": narrative,
        "review_status": "Pending human review",
        "synthetic_data": "Yes"
    }
    # Deliberately inject reproducible data-quality defects for later testing.
    # Missing structured fields may still be present in the narrative.
    if i % 17 == 0:
        row["age"] = ""
    if i % 23 == 0:
        row["event_onset_date"] = ""
    elif i % 41 == 0:
        row["event_onset_date"] = (received + timedelta(days=3)).isoformat()
    if i % 31 == 0:
        row["suspect_product"] = ""
    if i % 37 == 0:
        row["adverse_event"] = ""
    if i % 43 == 0:
        row["reporter_type"] = ""
    if i % 47 == 0:
        row["reported_seriousness"] = ""
    rows.append(row)

with OUTPUT.open("w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(rows)

print(f"Created {len(rows)} fictional records at {OUTPUT}")
