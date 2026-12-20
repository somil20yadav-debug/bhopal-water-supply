"""Module 4 — Pandas EDA.

Sourced CSVs se chart-ready derived CSVs (data/derived/) banata hai.
Koi naya number invent nahi hota — sirf share, cumulative, gap jaise
derived hisaab hain. Findings: docs/eda-insights.md

Run: python3 src/eda.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DERIVED = DATA / "derived"
DERIVED.mkdir(exist_ok=True)

MONTH_ORDER = ["January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November",
               "December"]


def main():
    supply = pd.read_csv(DATA / "supply_sources.csv")
    demand = pd.read_csv(DATA / "demand_capacity.csv")
    rain = pd.read_csv(DATA / "rainfall_normal.csv")
    lake = pd.read_csv(DATA / "lake_levels.csv")

    # 1) Source share (donut chart ke liye)
    s = supply[["source", "supply_mld"]].copy()
    s["share_pct"] = (100 * s["supply_mld"] / s["supply_mld"].sum()).round(1)
    s = s.sort_values("supply_mld", ascending=False)
    s.to_csv(DERIVED / "supply_share.csv", index=False)
    print(s.to_string(index=False))

    # 2) Monthly rainfall + cumulative (bar + line chart ke liye)
    rain["month"] = pd.Categorical(rain["month"], MONTH_ORDER, ordered=True)
    rain = rain.sort_values("month")
    r = rain[["month", "normal_rainfall_mm"]].copy()
    r["share_of_year_pct"] = (
        100 * r["normal_rainfall_mm"] / r["normal_rainfall_mm"].sum()).round(1)
    r["cumulative_mm"] = r["normal_rainfall_mm"].cumsum()
    r["cumulative_pct"] = (
        100 * r["cumulative_mm"] / r["normal_rainfall_mm"].sum()).round(1)
    r.to_csv(DERIVED / "rainfall_monthly.csv", index=False)
    annual = r["normal_rainfall_mm"].sum()
    monsoon = r.loc[r["month"].isin(
        ["June", "July", "August", "September"]), "normal_rainfall_mm"].sum()
    print(f"\nAnnual normal {annual:.0f} mm, monsoon {monsoon:.0f} mm "
          f"({100 * monsoon / annual:.1f}%)")

    # 3) Season summary
    def season(m):
        if m in ("June", "July", "August", "September"):
            return "Monsoon (Jun-Sep)"
        if m in ("October", "November"):
            return "Post-monsoon (Oct-Nov)"
        if m in ("December", "January", "February"):
            return "Winter (Dec-Feb)"
        return "Summer (Mar-May)"

    r["season"] = r["month"].astype(str).map(season)
    seasons = (r.groupby("season", as_index=False)["normal_rainfall_mm"]
                 .sum().rename(columns={"normal_rainfall_mm": "rainfall_mm"}))
    seasons["share_pct"] = (100 * seasons["rainfall_mm"] / annual).round(1)
    seasons = seasons.sort_values("rainfall_mm", ascending=False)
    seasons.to_csv(DERIVED / "rainfall_seasons.csv", index=False)
    print(seasons.to_string(index=False))

    # 4) Demand vs capacity ladder (bar chart ke liye)
    d = demand[["metric", "value_mld"]].copy()
    cap = float(d.loc[d["metric"] == "Installed supply capacity",
                      "value_mld"].iloc[0])
    d["pct_of_capacity"] = (100 * d["value_mld"] / cap).round(1)
    d["gap_vs_capacity_mld"] = d["value_mld"] - cap
    d.to_csv(DERIVED / "demand_vs_capacity.csv", index=False)
    print("\n" + d.to_string(index=False))

    # 5) Upper Lake level position (gauge/KPI ke liye)
    ul = lake[(lake["water_body"] == "Upper Lake")
              & (lake["unit"] == "feet")].set_index("metric")["value"]
    ftl = float(ul["Full Tank Level"])
    low = float(ul["Historic minimum level"])
    reported = float(ul["Reported level 2026"])
    position = pd.DataFrame([{
        "full_tank_level_ft": ftl,
        "historic_min_ft": low,
        "reported_2026_ft": reported,
        "below_ftl_ft": round(ftl - reported, 2),
        "above_historic_min_ft": round(reported - low, 2),
        "usable_range_used_pct": round(
            100 * (reported - low) / (ftl - low), 1),
    }])
    position.to_csv(DERIVED / "upper_lake_position.csv", index=False)
    print("\n" + position.to_string(index=False))
    print("\nDerived CSVs data/derived/ mein ban gaye")


if __name__ == "__main__":
    main()
