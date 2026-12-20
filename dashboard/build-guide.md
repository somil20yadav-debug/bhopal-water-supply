# Power BI Build Guide (Module 6) — Laptop Sitting

Design lock hai: `docs/dashboard-lock.md` (light white-teal).
Ye guide usi design ko Power BI Desktop mein banane ke steps hai.
Somil ke laptop par 1–2 sitting mein hoga; backend ka saara saaman
(data, model, DAX) taiyaar hai.

## Taiyaari (5 minute)
1. Power BI Desktop kholo (Microsoft Store se free).
2. Get Data > Text/CSV se ye files import karo:
   `data/supply_sources.csv`, `data/demand_capacity.csv`,
   `data/rainfall_normal.csv`, `data/lake_levels.csv`,
   `data/derived/supply_share.csv`, `data/derived/rainfall_seasons.csv`,
   `data/derived/demand_vs_capacity.csv`.
   Table naam `data-model.md` wale rakho.
3. `dax-measures.dax` se measures ek-ek karke paste karo.

## Page setup
- Page size 16:9, background `#F4F8F9`.
- Theme colours: teal primary `#0E5A6D`, halka teal `#12809C`,
  amber `#F5A623` sirf risk ke liye, safed cards, halki shadow,
  rounded corners.

## Layout (upar se neeche, locked design jaisa)
1. **Header** — title "Bhopal Water Analytics", subtitle
   "Rainfall, lake levels and city water supply", right mein
   "Last refreshed" card.
2. **4 KPI cards** — Lake Level (1,659.55 ft, FTL 1,666.8 ft),
   Rainfall Annual (1,090 mm, monsoon 91.7%), Water Supply
   (475 MLD / capacity 514), Shortage Risk (Moderate, amber).
3. **Beech ki row** — Rainfall by Season bar chart (999/42/29/20 mm),
   Map of Bhopal Lakes (Upper Lake, Kolar, Kerwa markers),
   Demand vs Capacity ladder (440/470/475/514/541/575 MLD).
4. **Neeche ki row** — Water Supply by Source donut
   (35.8/35.8/24.2/4.2%), Key Insights (docs/insights.md se 4 bullet).
   Zone-wise table abhi nahi — verified zone data nahi hai, mock ke
   number nahi daalne.
5. **Footer** — "Sources: IMD rainfall normal, BMC figures (TOI/FPJ),
   har row ka source repo ke CSVs mein" + data-as-of date.

## Acceptance test
Final dashboard ko locked reference ke saath side-by-side rakho:
layout, rang, card ki jagah, chart type match hone chahiye.
Power BI mein pixel-perfect copy nahi banti (map/icons/font spacing
mein halka farak aayega) — ye pehle se tay hai, thoda 19-20 chalega.

## Live scheduled refresh
1. Report ko Power BI Service (app.powerbi.com) par publish karo.
2. Dataset settings mein data source ko GitHub repo ke CSVs se jodo
   (Web connector se raw CSV URL) ya OneDrive/SharePoint par rakhi
   CSV copy se.
3. Scheduled refresh on karo (roz ya hafte mein ek baar).
4. Jab naya sourced data CSV mein aayega (nayi baarish/lake level),
   dashboard khud update hoga; header mein "Last refreshed" date
   dikhegi. Bina source ke number kabhi mat badalna.

## Screenshot
Dashboard ban jaye to screenshot lekar repo ke `dashboard/` folder
mein daalna hai (binary file hai, GitHub website se upload hoga).
