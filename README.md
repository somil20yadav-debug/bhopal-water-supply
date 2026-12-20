# Bhopal Rainfall, Lake & Water Supply Analytics

How much rain does Bhopal get, how do its lakes respond, and is the city's
water supply keeping up?

This project answers that with public data only — IMD Bhopal rainfall,
Madhya Pradesh Water Resources Department lake levels, and Bhopal Municipal
Corporation / PHED supply figures — building toward SQL analysis, an Excel
workbook and a Power BI dashboard. Every data row will carry its source name
and URL; numbers that cannot be verified will not be in the data.

## Status

- [x] Dashboard design locked (20 Dec 2026) — see `docs/dashboard-lock.md`
- [ ] Module 1 — Data collection (rainfall, lake levels, water supply)
- [ ] Module 2 — Cleaning + SQLite
- [ ] Module 3 — SQL queries (seasonal rainfall, lake response, zone supply)
- [ ] Module 4 — Pandas EDA
- [ ] Module 5 — Excel workbook
- [ ] Module 6 — Dashboard (Power BI + screenshots)
- [ ] Module 7 — Insights + shortage/risk analysis
- [ ] Module 8 — Resume bullets + viva prep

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

## Honest limits

- No data is published in this repo yet; Module 1 adds it with per-row
  source URLs. Nothing here is estimated or invented.
- Zone-wise supply and per-capita figures depend on what BMC/PHED publish;
  gaps will be stated, not filled with guesses.
