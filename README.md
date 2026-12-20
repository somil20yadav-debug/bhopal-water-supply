# Bhopal Rainfall, Lake & Water Supply Analytics

How much rain does Bhopal get, how do its lakes respond, and is the city's
water supply keeping up?

This project answers that with public data only — IMD Bhopal rainfall,
Madhya Pradesh Water Resources Department lake levels, and Bhopal Municipal
Corporation / PHED supply figures — with SQL analysis, Pandas EDA, an Excel
workbook script and a Power BI dashboard model (assembly pending). Every data row will carry its source name
and URL; numbers that cannot be verified will not be in the data.

## Status

- [x] Dashboard design locked (20 Dec 2026) — see `docs/dashboard-lock.md`
- [x] Module 1 — Data collection (rainfall, lake levels, water supply) — pushed 20 Dec 2026
- [x] Module 2 — Cleaning + SQLite (`src/build_db.py`, `sql/schema.sql`)
- [x] Module 3 — SQL queries, 10 questions (`sql/queries.sql`, results in `docs/sql-results.md`)
- [x] Module 4 — Pandas EDA (`src/eda.py`, derived CSVs, `docs/eda-insights.md`)
- [x] Module 5 — Excel workbook script (`src/build_excel.py`, `docs/excel-guide.md`)
- [x] Module 6 — Dashboard data model + DAX + build guide (`dashboard/`)
- [ ] Power BI dashboard assembly — **pending**, laptop sitting with the locked design; screenshots after that
- [x] Module 7 — Insights + shortage/risk analysis (`docs/insights.md`)
- [x] Module 8 — Resume bullets + viva prep (`docs/resume-bullets.md`, `docs/viva-qa.md`)

## Dashboard (locked design)

Light white-teal Power BI layout: 4 KPI cards (lake level, annual rainfall,
water supply, shortage risk), lake-level trend, Bhopal lakes map, seasonal
rainfall vs long-term average, supply-by-source donut and a zone-wise supply
table. The reference image and full spec are in `docs/`. Numbers in the
reference mock are sample only — the real dashboard will use sourced data,
with a scheduled refresh and a visible "last refreshed" date.

## Planned sources

- IMD Bhopal — rainfall (monthly/seasonal, long-term average)
- MP Water Resources Department — Upper/Lower Lake, Kolar, Kerwa levels
- Bhopal Municipal Corporation / PHED — supply by source and zone

## Early signals (Module 1 data)

- Four surface sources supply about **475 MLD**: Upper Lake 115, Kolar 170,
  Narmada 170, Kerwa 20. Installed capacity is 514 MLD.
- Average consumption is about 440 MLD and summer peak demand about
  **470 MLD**; BMC projects **541 MLD needed by 2030** (a projection, not a
  measured figure). AMRUT-2.0 expansion would take capacity to 575 MLD.
- Normal annual rainfall is about **1,090 mm**, with roughly 92% falling in
  the June–September monsoon (IMD 1951–2000 district normals).
- Upper Lake Full Tank Level is 1,666.8 ft against a historic minimum of
  1,652 ft; a reported 2026 level of 1,659.55 ft left about 15% of the city
  on alternate-day supply.

## Honest limits

- Every data row carries its source name and URL. The 2030 figure is a BMC
  projection and is labelled as such; nothing is invented.
- Zone-wise supply and per-capita figures depend on what BMC/PHED publish;
  gaps will be stated, not filled with guesses.
