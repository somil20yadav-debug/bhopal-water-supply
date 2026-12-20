# Modules 2–8 Study Notes — Bhopal Water (15 minute, Hinglish)

## Kahani yaad rakh
475 MLD supply, 514 capacity, 470 peak demand, 2030 mein 541 chahiye
(BMC projection). Baarish 1,090 mm, 92% monsoon mein. Pipeline 71.6%,
local lakes 28.4%. Bas ye number yaad hain to poora project samjha sakta hai.

## Module 2 — Cleaning + SQLite
- `src/build_db.py` CSVs saaf karke SQLite db banata hai.
- Cleaning matlab: extra space hatana, duplicate check, number hai ya
  nahi check, har row mein source hai ya nahi.
- DB binary hai, repo mein nahi jaati — script chalao, db ban jayegi.
  Schema `sql/schema.sql` mein hai.

## Module 3 — SQL
- 10 sawal `sql/queries.sql` mein, jawab `docs/sql-results.md` mein.
- Yaad rakh: share % nikaalna, gap nikaalna (capacity − peak = 44),
  season total, lake FTL se kitna neeche (7.25 ft).
- SQL ka fayda: sawal badlo, jawab turant; Excel mein haath se karna padta.

## Module 4 — Pandas EDA
- `src/eda.py` chart-ready derived CSVs banata hai (`data/derived/`).
- Findings `docs/eda-insights.md` mein: pipeline 71.6%, monsoon 91.7%,
  peak capacity ka 91.4%, 2030 gap 27 MLD, lake range ka 51%.
- EDA matlab data ko ghuma-fira kar pattern dhoondhna, naya data banana nahi.

## Module 5 — Excel
- `src/build_excel.py` 5-sheet workbook banata hai, formula ke saath.
- Formula wali jagah: headroom, 2030 gap, share %, rainfall SUM.
- Workbook binary hai, repo mein script + guide hai.

## Module 6 — Dashboard
- Design lock: light white-teal, 4 KPI card, donut, season chart, map.
- `dashboard/` mein data model, 14 DAX measures, build guide taiyaar hai.
- **Power BI mein jodna baaki hai** — laptop sitting mein hoga.
  Interview mein yahi bolna, bana hua mat bolna.
- Live refresh: scheduled refresh se CSV update = dashboard update.

## Module 7 — Insights
- 5 findings `docs/insights.md` mein. Risk **Moderate (amber)**.
- Wajah: peak margin sirf 44 MLD, 2030 gap +27, pipeline par 71.6%
  nirbharta, baarish 91.7% monsoon mein simti.

## Module 8 — Resume + Viva
- Bullets `docs/resume-bullets.md` mein, har bullet mein number hai.
- Viva ke 20 sawal-jawab `docs/viva-qa.md` mein.
- Zone-wise data verified nahi mila — gap saaf likha hai, guess nahi.
  Ye imaandaari interview mein plus point hai.
