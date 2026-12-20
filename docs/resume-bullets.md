# Resume Bullets — Bhopal Water Supply Analytics

Har bullet mein asli number hai; sab Module 1 ke sourced data se
(IMD rainfall normal, BMC figures). 2030 wala BMC projection hai.

- Analysed Bhopal's 475 MLD municipal water supply across 4 surface
  sources (Kolar 170, Narmada 170, Upper Lake 115, Kerwa 20 MLD) and
  found pipeline sources supply 71.6% of the city while local lakes
  supply only 28.4%.
- Built a SQLite database and 10 SQL queries over 27 sourced records
  (every row carries source name + URL) to measure demand-capacity
  gaps: peak demand 470 MLD is 91.4% of the 514 MLD installed
  capacity, leaving only 44 MLD headroom.
- Used Python/Pandas EDA on IMD 1951–2000 rainfall normals (1,090 mm/year)
  to show 999 mm (91.7%) falls in the June–September monsoon, with
  August (356 mm) and July (339 mm) alone contributing ~64% of the year.
- Quantified shortage risk: BMC's projected 2030 demand of 541 MLD
  exceeds current 514 MLD capacity by 27 MLD, while the approved
  AMRUT-2.0 expansion to 575 MLD would leave 34 MLD headroom.
- Tracked Upper Lake stress from reported levels — 1,659.55 ft in 2026
  against a 1,666.8 ft Full Tank Level and 1,652 ft historic minimum
  (~51% of usable range), when ~15% of the city was on alternate-day supply.
- Built a 5-sheet Excel workbook (openpyxl) with live formulas for
  source share (35.8/35.8/24.2/4.2%), peak headroom (44 MLD) and the
  2030 gap (27 MLD), plus conditional formatting on the shortage gap.
- Designed a Power BI dashboard data model with 14 DAX measures
  (supply, capacity, monsoon share, shortage risk) over 8 tables and
  a scheduled-refresh plan so new rainfall/lake data updates the
  dashboard automatically. (Dashboard assembly on laptop pending.)
