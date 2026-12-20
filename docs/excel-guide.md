# Excel Workbook Guide (Module 5)

Workbook binary (.xlsx) hai, repo mein nahi jaati. Banana hai to:

```bash
pip install openpyxl
python3 src/build_excel.py   # bhopal_water.xlsx ban jayegi
```

## Sheets
1. **Summary** — KPI table (supply 475, capacity 514, average 440,
   peak 470, 2030 projection 541, expansion ke baad 575 MLD) aur neeche
   teen **formula** rows:
   - Headroom at peak `=B6-B8` → 44 MLD
   - 2030 gap vs capacity `=B9-B6` → 27 MLD (positive ho to amber highlight,
     conditional formatting lagi hai)
   - Peak as % of capacity `=100*B8/B6` → 91.4%
   Number badlo to hisaab khud badal jayega — yahi formula ka fayda hai.
2. **Supply by Source** — 4 source + `share_pct` formula column
   (`=100*B2/SUM($B$2:$B$5)`), filter + freeze pane laga hai.
3. **Demand & Capacity** — demand_capacity.csv jaisa hai waisa, source ke saath.
4. **Rainfall Normal** — 12 mahine + neeche `=SUM` se annual total
   (1,090 mm) aur monsoon total (999 mm).
5. **Lake Levels** — Upper Lake/Narmada ke level records, source ke saath.

## Style
Teal header (#0E5A6D, dashboard design se match), safed cards jaisa saaf
layout, amber sirf warning (2030 gap) ke liye.

## Sachai
2030 wala 541 MLD BMC ka **projection** hai — sheet mein aise hi label hai.
Zone-wise data verified nahi hai, isliye sheet nahi banayi gayi.
