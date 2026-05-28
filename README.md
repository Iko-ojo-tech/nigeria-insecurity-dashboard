# Nigeria Insecurity Dashboard — 2014 to 2026

**Author:** Atoku Emmanuel Iko-Ojo  
**Stack:** Python · Plotly Dash · Pandas

---

## Overview

An interactive data analytics dashboard visualising Nigeria's insecurity crisis from 2014 to 2026. Built using Python and Plotly Dash, it tells the full story of violence in Nigeria — from the Boko Haram peak under Jonathan to the banditry surge under Buhari, and the ongoing Middle Belt massacres under Tinubu.

The dashboard covers:

- Annual violent fatalities (2014–2024) with trend line
- Christian casualty estimates — two-source comparison (Open Doors vs Intersociety)
- Conflict type breakdown — battles, civilian attacks, riots, explosions (ACLED)
- Regional hotspots — top states by incident count
- Deaths by armed actor — Boko Haram, bandits, Fulani militants, IPOB, others
- Government-era comparison — Jonathan vs Buhari vs Tinubu
- Yearly fatality line chart mapped to administrations
- Key analyst findings with full source attribution

---

## Data Sources

All figures are sourced from verifiable, publicly available data:

| Source | Data Used |
|---|---|
| ACLED (Armed Conflict Location & Event Data) | Annual fatalities, conflict types, state incidents, actor-level data |
| PMC / Injury Prevention (2023) | 16-year violence analysis, annual totals 2006–2021 |
| US State Dept Religious Freedom Reports (2021–2024) | Christian casualties (Open Doors figures) |
| Open Doors World Watch List (2021–2025) | Conservative Christian casualty estimates |
| Intersociety | Higher Christian casualty estimates (calendar year) |
| Amnesty International Nigeria | Middle Belt death toll since 2023 |
| EUAA Nigeria Security Situation Report (2025) | Conflict type breakdown, state-level data |
| Nextier Violent Conflicts Database | Banditry, kidnapping, herder-farmer statistics |
| Council on Foreign Relations Nigeria Security Tracker | Government-era fatality comparison |
| BSIL (Beacon Security & Intelligence) | Buhari vs Tinubu comparative analysis |
| Within Nigeria / NBS CESPS (2024) | Broader mortality survey estimates |
| The Conversation / ACLED analysis (2023) | Peer-reviewed administration-era comparison |

> ⚠ **Transparency note:** All figures represent reported or estimated deaths. True totals are likely higher due to underreporting in active conflict zones, restricted humanitarian access, and gaps in civil registration. Christian casualty figures vary significantly between sources — both conservative and higher estimates are shown.

---

## How to Run

**1. Clone the repository**
```bash
git clone https://github.com/Iko-ojo-tech/nigeria-insecurity-dashboard.git
cd nigeria-insecurity-dashboard
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Run the dashboard**
```bash
python app.py
```

**4. Open in your browser**
```
http://127.0.0.1:8050
```

---

## Project Structure

```
nigeria-insecurity-dashboard/
│
├── app.py              # Main dashboard application
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

---

## Key Findings

- **2014** was the deadliest single year (22,873 deaths) — driven by Boko Haram's peak territorial expansion and the Chibok abduction.
- **The Buhari era (2015–2023)** produced the highest cumulative toll at **59,279 ACLED fatalities** — the worst of any administration.
- **Christian casualties** are estimated at 4,000–8,000+ per year from 2020 to 2024, making Nigeria responsible for approximately 90% of global Christian persecution deaths (Open Doors 2024).
- **The Middle Belt** (Plateau, Benue, Kaduna) emerged as the new epicentre of violence from 2020 onward, with Fulani militant attacks on Christian farming communities driving mass displacement.
- **The Tinubu administration** recorded 18,572 fatalities in its first two years, with major massacres continuing in 2025 — including 280 killed in Benue (Yelewata, June 2025) and 85 in one week in Benue (June 2025).
- The **NBS Crime Survey (CESPS)** estimated 614,937 people killed between May 2023 and April 2024 — far higher than conflict databases, reflecting the scale of unreported violence.

---

## About

This project demonstrates applied data analytics and dashboard development skills — combining real-world conflict data, multi-source research, and Python visualisation tools to tell a clear, evidence-based story about a complex and ongoing humanitarian crisis.
