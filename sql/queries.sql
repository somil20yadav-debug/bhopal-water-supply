-- Module 3 — SQL sawal. Har query ke upar sawal likha hai.
-- Results: docs/sql-results.md (src/run_queries.py se bane hain)

-- Q1. Har source kul supply ka kitna percent deta hai?
SELECT source, supply_mld,
       ROUND(100.0 * supply_mld / (SELECT SUM(supply_mld) FROM supply_sources), 1) AS share_pct
FROM supply_sources
ORDER BY supply_mld DESC;

-- Q2. Pipeline wale source (Kolar + Narmada) vs lake wale (Upper Lake + Kerwa)?
SELECT CASE WHEN source IN ('Kolar Dam', 'Narmada River')
            THEN 'Pipeline (Kolar+Narmada)' ELSE 'Local lakes (Upper+Kerwa)' END AS group_name,
       SUM(supply_mld) AS mld,
       ROUND(100.0 * SUM(supply_mld) / (SELECT SUM(supply_mld) FROM supply_sources), 1) AS share_pct
FROM supply_sources
GROUP BY group_name
ORDER BY mld DESC;

-- Q3. Demand aur capacity ke beech kitna gap bacha hai?
SELECT
  (SELECT value_mld FROM demand_capacity WHERE metric = 'Installed supply capacity') AS capacity_mld,
  (SELECT value_mld FROM demand_capacity WHERE metric = 'Peak daily demand') AS peak_demand_mld,
  (SELECT value_mld FROM demand_capacity WHERE metric = 'Installed supply capacity')
    - (SELECT value_mld FROM demand_capacity WHERE metric = 'Peak daily demand') AS headroom_mld,
  ROUND(100.0 * (SELECT value_mld FROM demand_capacity WHERE metric = 'Peak daily demand')
    / (SELECT value_mld FROM demand_capacity WHERE metric = 'Installed supply capacity'), 1) AS peak_vs_capacity_pct;

-- Q4. Aaj ki supply average khapat se kitni zyada/kam hai?
SELECT
  (SELECT value_mld FROM demand_capacity WHERE metric = 'Total daily supply (four sources)') AS supply_mld,
  (SELECT value_mld FROM demand_capacity WHERE metric = 'Average daily consumption') AS avg_consumption_mld,
  (SELECT value_mld FROM demand_capacity WHERE metric = 'Total daily supply (four sources)')
    - (SELECT value_mld FROM demand_capacity WHERE metric = 'Average daily consumption') AS surplus_mld;

-- Q5. 2030 ki projected demand (BMC projection) ke saamne kitni kami padegi?
SELECT
  (SELECT value_mld FROM demand_capacity WHERE metric = 'Projected demand 2030') AS demand_2030_mld,
  (SELECT value_mld FROM demand_capacity WHERE metric = 'Installed supply capacity') AS capacity_now_mld,
  (SELECT value_mld FROM demand_capacity WHERE metric = 'Projected demand 2030')
    - (SELECT value_mld FROM demand_capacity WHERE metric = 'Installed supply capacity') AS gap_vs_capacity_mld,
  (SELECT value_mld FROM demand_capacity WHERE metric = 'Capacity after AMRUT-2.0 expansion')
    - (SELECT value_mld FROM demand_capacity WHERE metric = 'Projected demand 2030') AS headroom_after_expansion_mld;

-- Q6. Baarish monsoon mein kitni simti hui hai?
SELECT
  ROUND(SUM(normal_rainfall_mm), 0) AS annual_mm,
  ROUND(SUM(CASE WHEN month_no BETWEEN 6 AND 9 THEN normal_rainfall_mm END), 0) AS monsoon_jun_sep_mm,
  ROUND(100.0 * SUM(CASE WHEN month_no BETWEEN 6 AND 9 THEN normal_rainfall_mm END)
        / SUM(normal_rainfall_mm), 1) AS monsoon_share_pct
FROM rainfall_normal;

-- Q7. Sabse geele aur sabse sookhe mahine kaun se hain?
SELECT month, normal_rainfall_mm
FROM rainfall_normal
ORDER BY normal_rainfall_mm DESC
LIMIT 3;

SELECT month, normal_rainfall_mm
FROM rainfall_normal
ORDER BY normal_rainfall_mm ASC
LIMIT 3;

-- Q8. Season-wise baarish (dashboard ke bar chart ke liye)
SELECT CASE
         WHEN month_no BETWEEN 6 AND 9 THEN 'Monsoon (Jun-Sep)'
         WHEN month_no IN (10, 11) THEN 'Post-monsoon (Oct-Nov)'
         WHEN month_no IN (12, 1, 2) THEN 'Winter (Dec-Feb)'
         ELSE 'Summer (Mar-May)' END AS season,
       ROUND(SUM(normal_rainfall_mm), 0) AS rainfall_mm
FROM rainfall_normal
GROUP BY season
ORDER BY rainfall_mm DESC;

-- Q9. Upper Lake apne Full Tank Level se kitna neeche gaya tha (2026 report)?
SELECT
  (SELECT value FROM lake_levels WHERE water_body = 'Upper Lake' AND metric = 'Full Tank Level') AS ftl_ft,
  (SELECT value FROM lake_levels WHERE water_body = 'Upper Lake' AND metric = 'Reported level 2026') AS reported_2026_ft,
  (SELECT value FROM lake_levels WHERE water_body = 'Upper Lake' AND metric = 'Historic minimum level') AS historic_min_ft,
  ROUND((SELECT value FROM lake_levels WHERE water_body = 'Upper Lake' AND metric = 'Full Tank Level')
      - (SELECT value FROM lake_levels WHERE water_body = 'Upper Lake' AND metric = 'Reported level 2026'), 2) AS below_ftl_ft,
  ROUND((SELECT value FROM lake_levels WHERE water_body = 'Upper Lake' AND metric = 'Reported level 2026')
      - (SELECT value FROM lake_levels WHERE water_body = 'Upper Lake' AND metric = 'Historic minimum level'), 2) AS above_historic_min_ft;

-- Q10. Har table mein kitne sourced records hain (data quality check)?
SELECT 'supply_sources' AS table_name, COUNT(*) AS rows_with_source FROM supply_sources WHERE source_url <> ''
UNION ALL SELECT 'demand_capacity', COUNT(*) FROM demand_capacity WHERE source_url <> ''
UNION ALL SELECT 'rainfall_normal', COUNT(*) FROM rainfall_normal WHERE source_url <> ''
UNION ALL SELECT 'lake_levels', COUNT(*) FROM lake_levels WHERE source_url <> '';
