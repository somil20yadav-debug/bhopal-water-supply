# Dashboard Data Model (Module 6)

Power BI mein ye tables import hongi — sab Module 1 ke sourced CSVs aur
Module 4 ke derived CSVs se. Koi number haath se type nahi hoga.

## Tables
| Table | Source file | Rows | Kaam |
|---|---|---|---|
| SupplySources | `data/supply_sources.csv` | 4 | Donut chart, supply KPI |
| DemandCapacity | `data/demand_capacity.csv` | 6 | KPI cards, gap hisaab |
| RainfallNormal | `data/rainfall_normal.csv` | 12 | Season/month bar chart |
| LakeLevels | `data/lake_levels.csv` | 5 | Lake level KPI |
| SupplyShare | `data/derived/supply_share.csv` | 4 | Donut labels (%) |
| RainfallSeasons | `data/derived/rainfall_seasons.csv` | 4 | Season chart |
| DemandVsCapacity | `data/derived/demand_vs_capacity.csv` | 6 | Demand ladder chart |
| UpperLakePosition | `data/derived/upper_lake_position.csv` | 1 | Lake gauge |

## Relationships
Tables chhoti aur alag-alag sawalon ke liye hain, isliye star schema ki
zaroorat nahi — har visual apni table se banta hai. KPI measures
`dax-measures.dax` mein hain.

## KPI cards (locked design ke hisaab se)
1. **Lake Level** — Upper Lake reported level 1,659.55 ft
   (FTL 1,666.8 ft ke saamne). Design mock mein metre tha; asli data
   feet mein hai, isliye card par ft likhega — unit invent nahi karenge.
2. **Rainfall Annual** — 1,090 mm normal, monsoon share 91.7%.
3. **Water Supply** — 475 MLD (capacity 514 MLD).
4. **Shortage Risk** — Moderate (amber): peak demand capacity ka 91.4%,
   2030 projected demand capacity se 27 MLD zyada.

## Panels
- **Rainfall by Season** — RainfallSeasons bar chart (Monsoon 999 mm,
  Post-monsoon 42, Winter 29, Summer 20).
- **Water Supply by Source** — donut: Kolar 35.8%, Narmada 35.8%,
  Upper Lake 24.2%, Kerwa 4.2%.
- **Demand vs Capacity** — ladder bar: 440 / 470 / 475 / 514 / 541 / 575 MLD.
- **Map of Bhopal Lakes** — Upper Lake, Kolar, Kerwa, Narmada markers
  (sirf location dikhana hai, koi naya number nahi).
- **Key Insights** — `docs/insights.md` ke 4 bullet.
- **Zone-wise table** — **abhi nahi bharega.** Zone-wise verified data
  BMC/PHED se nahi mila; mock ke number asli dashboard mein nahi jayenge.
  Uski jagah Demand vs Capacity panel rahega, design ka layout waisa hi.

## Live refresh
Data CSVs GitHub repo mein hain. Power BI Service mein scheduled refresh
lagane se jab repo/CSV update hoga, dashboard khud update hoga aur
"Last refreshed" date dikhegi. Steps `build-guide.md` mein hain.
Rainfall/lake data samay ke saath badalta hai, isliye ye dashboard
sach mein live rahega — jab naya sourced data CSV mein aayega.
