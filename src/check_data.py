"""Bhopal water data sanity checks. Run: python3 src/check_data.py"""
import csv
import pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"


def load(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    for name in ["supply_sources.csv", "demand_capacity.csv",
                 "rainfall_normal.csv", "lake_levels.csv"]:
        rows = load(name)
        missing = sum(1 for r in rows if not r.get("source_url"))
        print(f"{name}: {len(rows)} rows, rows missing source_url: {missing}")
        assert missing == 0, f"{name} has rows without a source"

    supply = load("supply_sources.csv")
    total = sum(float(r["supply_mld"]) for r in supply)
    print(f"Total supply from four sources: {total:.0f} MLD")
    assert total == 475

    rain = load("rainfall_normal.csv")
    annual = sum(float(r["normal_rainfall_mm"]) for r in rain)
    monsoon = sum(float(r["normal_rainfall_mm"]) for r in rain
                  if r["month"] in ("June", "July", "August", "September"))
    print(f"Normal annual rainfall: {annual:.0f} mm, "
          f"Jun-Sep monsoon: {monsoon:.0f} mm ({monsoon / annual:.0%} of year)")

    demand = {r["metric"]: float(r["value_mld"])
              for r in load("demand_capacity.csv")}
    print(f"Peak demand {demand['Peak daily demand']:.0f} MLD vs "
          f"capacity {demand['Installed supply capacity']:.0f} MLD; "
          f"2030 need {demand['Projected demand 2030']:.0f} MLD")
    print("All checks passed.")


if __name__ == "__main__":
    main()
