# EDA Insights (Module 4)

`src/eda.py` se bane derived CSVs (`data/derived/`) par based findings.
Har number Module 1 ke sourced data se derived hai; naya data nahi joda gaya.

## Findings

1. **Pipeline par nirbharta:** Kolar + Narmada milkar 340 MLD dete hain,
   kul supply ka **71.6%**. Local lakes (Upper Lake + Kerwa) sirf 135 MLD
   (**28.4%**) — sheher ka paani zyadatar bahar se aata hai.
2. **Koi ek bada source nahi:** sabse bade do source barabar hain —
   Kolar 35.8% aur Narmada 35.8%; Upper Lake 24.2%, Kerwa sirf 4.2%.
   Ek pipeline band ho to ~36% supply ek saath risk mein padti hai.
3. **Baarish 4 mahine mein simti hai:** saal ke 1,090 mm normal mein se
   **999 mm (91.7%)** June–September mein girta hai. August (356 mm) aur
   July (339 mm) milkar hi saal ka ~64% de dete hain; baaki 8 mahine
   kul 91 mm.
4. **Peak par sirf 44 MLD headroom:** capacity 514 MLD, peak demand
   470 MLD — peak capacity ka **91.4%** hai. Average khapat 440 MLD ke
   saamne supply 475 MLD hai, yani aam din mein 35 MLD surplus, par
   garmi mein margin patla ho jata hai.
5. **2030 mein capacity se aage demand:** BMC projection 541 MLD hai —
   aaj ki capacity se **27 MLD zyada**. AMRUT-2.0 expansion (575 MLD)
   ke baad 34 MLD headroom bachega. (Projection hai, pakka number nahi.)
6. **Upper Lake aadhe range par tha:** 2026 reported level 1,659.55 ft,
   Full Tank Level (1,666.8 ft) se 7.25 ft neeche aur historic minimum
   (1,652 ft) se 7.55 ft upar — usable range ka lagbhag **51%**.

## Derived files
- `data/derived/supply_share.csv` — donut chart ke liye
- `data/derived/rainfall_monthly.csv` — monthly + cumulative
- `data/derived/rainfall_seasons.csv` — season bar chart
- `data/derived/demand_vs_capacity.csv` — demand ladder
- `data/derived/upper_lake_position.csv` — lake gauge/KPI

## Gap (saaf likha hai)
Zone-wise supply, per-capita (LPCD) aur saal-dar-saal lake level series ka
verified public data abhi nahi mila — isliye woh analysis nahi ki gayi.
Dashboard ka zone table tabhi bharega jab BMC/PHED ka verified data milega.
