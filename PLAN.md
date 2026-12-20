# Bhopal Rainfall, Lake & Water Analytics

## What
Bhopal mein kitni baarish hoti hai, lakes (Upper/Lower, Kolar, Kerwa) ka
level usse kaise badalta hai, aur sheher ki water supply demand ke saath
chal pa rahi hai ya shortage risk badh raha hai — public data se
dashboard-ready analysis.

## Why
- Somil Bhopal based hai; ye uske apne sheher ka asli sawaal hai, generic
  Kaggle project nahi.
- Rainfall/lake data samay ke saath update hota hai, isliye dashboard
  scheduled refresh ke saath sach mein live rahega.
- Saara data public aur verifiable hai (IMD, MP WRD, BMC/PHED).

## Result (resume line, numbers data ke baad final honge)
"Analysed Bhopal rainfall, lake levels and municipal water supply using
IMD/WRD/BMC public data — seasonal patterns, lake response and zone-wise
shortage risk; built SQL + Excel + Power BI dashboard with scheduled
refresh."

## Modules
1. **Data collection** — rainfall, lake level, supply CSVs, har row mein
   source + URL.
2. Cleaning + SQLite schema.
3. SQL queries — seasonal rainfall vs average, lake response, zone supply.
4. Pandas EDA — charts, trends, correlations.
5. Excel workbook — pivot-style summaries, formulas.
6. Dashboard — Power BI (laptop sitting, design locked 20 Dec 2026) +
   screenshots Git par.
7. Insights report — 5 findings, shortage/risk analysis.
8. README + resume bullets + viva prep.

## Data sources (planned)
- IMD Bhopal — rainfall, long-term average.
- MP Water Resources Department — lake levels.
- BMC / PHED — supply by source/zone, coverage.

## Honest limits
- Dashboard reference ke numbers sample hain; asli data Module 1 se aayega.
- Zone-wise/per-capita figures sirf tab, jab BMC/PHED ka verified data mile;
  gap hoga to saaf likha jayega, guess nahi.
- Power BI mein locked design ka layout/rang/structure match hoga;
  pixel-perfect copy Power BI ki limit hai (Somil ko bataya gaya, usne
  thoda 19-20 accept kiya).
