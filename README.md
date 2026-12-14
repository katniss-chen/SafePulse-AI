# SafePulse AI
### Pharmacovigilance Triage & Safety Knowledge Hub

**Yi-Ting (Katniss) Chen, RN | MS Health Informatics student**

An educational, human-in-the-loop proof of concept for adverse event data quality, safety knowledge retrieval, analytics and cross-functional handoff in obesity and metabolic therapeutics.

**[Open the interactive demo](https://katniss-chen.github.io/SafePulse-AI/)** · [Power BI dashboard (PDF)](SafePulse_AI_Patient_Safety_Analytics_Full.pdf) · [AI evaluation](AI_VALIDATION_REPORT.md) · [Workflow validation](POWER_AUTOMATE_VALIDATION_REPORT.md)

> Synthetic data and fictional procedures only. This project is not a clinical decision support system, regulatory reporting system or validated production application.

## Problem & approach

Safety teams need reliable case information, traceable access to procedures, and consistent handoffs without losing human accountability. SafePulse AI explores a lightweight workflow that preserves source-reported information, identifies data-quality exceptions, retrieves relevant fictional standard operating procedures (SOPs), and generates review-ready summaries.

The project combines my nursing and business education with health informatics, data analysis, responsible AI and process automation.

## Results at a glance

| Component | Demonstrated result |
|---|---|
| Synthetic safety dataset | 500 fictional adverse event reports |
| Python data-quality checks | 111 flagged reports (22.2%); 389 with no issues detected |
| Reported seriousness | 100 reports marked serious by the fictional source |
| Python validation | 8 unit tests passed |
| SOP knowledge hub | 4 versioned fictional SOPs; 8 retrievable sections |
| Claude evaluation | 9 of 10 scenarios fully passed; 49 of 50 checklist items met |
| Power BI | Interactive report with 4 KPIs, event distribution, seriousness breakdown, monthly volume and a product filter |
| Power Automate | 4 test outputs matched the intended handoff/hold branches; see evidence limitations below |

Counts describe synthetic reports, not actual safety events, incidence rates or confirmed signals. The Claude evaluation is a small manual checklist assessment, not a general accuracy estimate. The Power Automate results are reported manual run outputs, not independent end-to-end validation.

## System architecture

```mermaid
flowchart TD
    A[500 synthetic adverse event reports] --> B[Python / pandas data validation]
    B --> C[Quality results CSV]
    C --> D[GitHub Pages case review]
    C --> E[Power BI analytics]
    F[Fictional versioned SOP library] --> G[Keyword retrieval and traceable sections]
    G --> D
    G --> H[Copy prompt to Claude manually]
    H --> I[Manual AI output evaluation]
    D --> J[Human review and decision log]
    J --> K[Approved review: download draft handoff]
    L[Manually entered synthetic case and review attestations] --> M{Both review and data quality confirmed?}
    M -->|Yes| N[Power Automate: handoff draft]
    M -->|No| O[Power Automate: hold message]
```

Power BI uses exported data. Claude and Power Automate are separately operated demonstrations; there is no live API connection or automatic synchronization between them and the website.

## Explore the modules

### 1. Adverse event data quality

Python and pandas check project-defined missing fields, date consistency, duplicate identifiers, age validity and permitted seriousness values. Original source values are retained. Rule failures are flagged for review rather than automatically corrected.

- [Synthetic dataset](data/synthetic_adverse_events.csv)
- [Python generator](scripts/generate_data.py)
- [Validation logic](scripts/data_validation.py)
- [Unit tests](scripts/test_data_validation.py)
- [Case-level quality results](reports/data_quality_results.csv)
- [Validation summary](reports/data_quality_summary.csv)

### 2. SOP Knowledge Hub and responsible AI

The static website retrieves relevant sections from a fictional SOP library using keyword matching. Users can review section identifiers and versions and copy a source-grounded prompt into Claude's chat interface. Claude responses were manually assessed against five criteria: source-grounded accuracy, citations, non-fabrication, human oversight and adherence to the requested guardrails.

Nine of ten scenarios met every criterion, including tests that asked the model to invent deadlines, fabricate citations, infer causality or bypass human review. One scenario required refinement because a completeness conclusion exceeded its evidence.

- [Versioned SOP library](sop_library.json)
- [AI output evaluation and validation report](AI_VALIDATION_REPORT.md)
- [Scenario-level evaluation results](ai_validation_results.csv)

This is retrieval-assisted prompting, not an integrated LLM service or production RAG pipeline.

### 3. Human review and handoff

The website supports a simulated review checklist, decision and rationale, review timestamp, and local audit-history export. The handoff download is gated by the latest recorded approval, with additional checks for unresolved data-quality flags. An educational draft is generated for mock team review, not clinical approval.

Review records are stored in the browser's local storage. This is not a secure, shared, immutable enterprise audit system.

### 4. Power BI — Patient Safety Analytics

The Power BI report visualizes fictional safety report volume and data quality using DAX measures, interactive filtering and charts. The unfiltered dataset shows 500 reports, 100 source-reported serious reports, 111 flagged reports and a 22.2% quality flag rate.

**[View dashboard PDF](SafePulse_AI_Patient_Safety_Analytics_Full.pdf)**

The PDF is a static snapshot; the Power BI Desktop report allows interactive filtering. The charted report counts do not establish causal associations or comparative product risks.

### 5. Power Automate — Safety Case Handoff

A manually triggered cloud flow evaluates two Boolean attestations: whether human review is approved and whether data-quality issues are resolved. An AND condition routes the case either to a structured handoff draft or to a hold notice.

| Human review | Data quality resolved | Intended branch |
|---|---|---|
| Yes | Yes | Ready for Team Review |
| Yes | No | Blocked |
| No | Yes | Blocked |
| No | No | Blocked |

The four observed output messages agreed with these intended branches. The last two input combinations should be cross-checked in run history for independent verification. The flow does not send emails or Teams messages, determine clinical seriousness, verify reviewer identity, or close cases automatically.

![Power Automate workflow design](screenshots/power_automate_workflow.png)

[Approved branch](screenshots/power_automate_approved.png) · [Blocked branch](screenshots/power_automate_blocked.png) · [Run history](screenshots/power_automate_run_history.png) · [Full validation report](POWER_AUTOMATE_VALIDATION_REPORT.md)

## Try the project

1. Open the [live website](https://katniss-chen.github.io/SafePulse-AI/).
2. Explore the synthetic case data and quality flags.
3. Search the SOP Knowledge Hub for a missing field, suspicious duplicate, or human review requirement.
4. Review the retrieved evidence and optional Claude prompt.
5. Record a simulated human review decision and inspect the handoff functionality.

To reproduce the Python component locally, clone the repository, open a terminal in the project root and run:

```bash
python -m pip install -r requirements.txt
python scripts/generate_data.py
python scripts/data_validation.py
python -m unittest discover -s scripts -p "test_*.py"
```

The GitHub Pages demo does not require a Python server, API key, or cloud account.

## Skills demonstrated

| Domain | Applied skills |
|---|---|
| Healthcare informatics | Clinical data interpretation, source fidelity, safety workflow design |
| Data analytics | Python, pandas, rule-based validation, Power BI, DAX |
| AI and knowledge management | Claude prompting, SOP retrieval, citation traceability, manual output evaluation |
| Digital collaboration | Power Automate, conditional branching, dynamic content, structured handoff drafts |
| Governance | Human oversight, exception routing, test documentation, limitations and responsible use |

## Limitations and future work

- The dataset, products and SOPs are fictional; no real patient or proprietary pharmaceutical data is used.
- Report counts and keyword matches are not clinical conclusions or confirmed safety signals.
- The system does not assess causality, regulatory reportability, medical seriousness or deadlines.
- Human approval and quality attestation do not establish clinical completeness or regulatory compliance.
- Future extensions could include authenticated reviewers, controlled audit storage, independent validation, governed enterprise knowledge retrieval, and approved system integrations. Those capabilities are not implemented.

## Author

**Yi-Ting (Katniss) Chen, RN**  
MS Health Informatics student · DePaul University  
Background in nursing, business management and clinical experience.

[GitHub profile](https://github.com/katniss-chen)

---
Independent educational portfolio project. No affiliation with or endorsement by a pharmaceutical company is implied.
