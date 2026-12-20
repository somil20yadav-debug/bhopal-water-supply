# SQL Results (Module 3)

`sql/queries.sql` ki queries `src/run_queries.py` se chalayi gayi.
Har number Module 1 ke sourced CSVs se hai; 2030 wala BMC
projection hai, measured figure nahi.

## Q1. Har source kul supply ka kitna percent deta hai?

| source | supply_mld | share_pct |
|---|---|---|
| Kolar Dam | 170.0 | 35.8 |
| Narmada River | 170.0 | 35.8 |
| Upper Lake | 115.0 | 24.2 |
| Kerwa Dam | 20.0 | 4.2 |

## Q2. Pipeline wale source (Kolar + Narmada) vs lake wale (Upper Lake + Kerwa)?

| group_name | mld | share_pct |
|---|---|---|
| Pipeline (Kolar+Narmada) | 340.0 | 71.6 |
| Local lakes (Upper+Kerwa) | 135.0 | 28.4 |

## Q3. Demand aur capacity ke beech kitna gap bacha hai?

| capacity_mld | peak_demand_mld | headroom_mld | peak_vs_capacity_pct |
|---|---|---|---|
| 514.0 | 470.0 | 44.0 | 91.4 |

## Q4. Aaj ki supply average khapat se kitni zyada/kam hai?

| supply_mld | avg_consumption_mld | surplus_mld |
|---|---|---|
| 475.0 | 440.0 | 35.0 |

## Q5. 2030 ki projected demand (BMC projection) ke saamne kitni kami padegi?

| demand_2030_mld | capacity_now_mld | gap_vs_capacity_mld | headroom_after_expansion_mld |
|---|---|---|---|
| 541.0 | 514.0 | 27.0 | 34.0 |

## Q6. Baarish monsoon mein kitni simti hui hai?

| annual_mm | monsoon_jun_sep_mm | monsoon_share_pct |
|---|---|---|
| 1090.0 | 999.0 | 91.7 |

## Q7. Sabse geele aur sabse sookhe mahine kaun se hain?

| month | normal_rainfall_mm |
|---|---|
| August | 356.0 |
| July | 339.0 |
| September | 192.0 |

| month | normal_rainfall_mm |
|---|---|
| April | 3.0 |
| February | 7.0 |
| March | 7.0 |

## Q8. Season-wise baarish (dashboard ke bar chart ke liye)

| season | rainfall_mm |
|---|---|
| Monsoon (Jun-Sep) | 999.0 |
| Post-monsoon (Oct-Nov) | 42.0 |
| Winter (Dec-Feb) | 29.0 |
| Summer (Mar-May) | 20.0 |

## Q9. Upper Lake apne Full Tank Level se kitna neeche gaya tha (2026 report)?

| ftl_ft | reported_2026_ft | historic_min_ft | below_ftl_ft | above_historic_min_ft |
|---|---|---|---|---|
| 1666.8 | 1659.55 | 1652.0 | 7.25 | 7.55 |

## Q10. Har table mein kitne sourced records hain (data quality check)?

| table_name | rows_with_source |
|---|---|
| supply_sources | 4 |
| demand_capacity | 6 |
| rainfall_normal | 12 |
| lake_levels | 5 |
