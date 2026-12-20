"""Module 2 — Cleaning + SQLite.

CSVs ko saaf karke (strip, type check, duplicate/missing check)
SQLite database banata hai. DB file binary hai, repo mein nahi jaati —
ye script chalao, db dobara ban jayegi.

Run: python3 src/build_db.py
"""
import csv
import pathlib
import sqlite3

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DB_PATH = ROOT / "bhopal_water.db"

MONTH_NO = {m: i + 1 for i, m in enumerate([
    "January", "February", "March", "April", "May", "June", "July",
    "August", "September", "October", "November", "December"])}


def load_clean(name):
    """CSV padho, har cell strip karo, khaali source_url par fail karo."""
    with open(DATA / name, newline="", encoding="utf-8") as f:
        rows = [{k: (v.strip() if isinstance(v, str) else v)
                 for k, v in r.items()} for r in csv.DictReader(f)]
    for r in rows:
        assert r.get("source_name") and r.get("source_url"), \
            f"{name}: row bina source ke hai: {r}"
    return rows


def main():
    supply = load_clean("supply_sources.csv")
    demand = load_clean("demand_capacity.csv")
    rain = load_clean("rainfall_normal.csv")
    lake = load_clean("lake_levels.csv")

    # Cleaning checks: duplicates, numeric values, poora saal
    assert len({r["source"] for r in supply}) == len(supply), "duplicate source"
    assert len({r["metric"] for r in demand}) == len(demand), "duplicate metric"
    assert {r["month"] for r in rain} == set(MONTH_NO), "12 mahine nahi hain"
    for r in supply:
        float(r["supply_mld"])
    for r in demand:
        float(r["value_mld"])
    for r in rain:
        float(r["normal_rainfall_mm"])
    for r in lake:
        float(r["value"])

    if DB_PATH.exists():
        DB_PATH.unlink()
    con = sqlite3.connect(DB_PATH)
    con.executescript((ROOT / "sql" / "schema.sql").read_text(encoding="utf-8"))
    con.executemany(
        "INSERT INTO supply_sources VALUES (?,?,?,?,?)",
        [(r["source"], float(r["supply_mld"]), r["note"],
          r["source_name"], r["source_url"]) for r in supply])
    con.executemany(
        "INSERT INTO demand_capacity VALUES (?,?,?,?,?)",
        [(r["metric"], float(r["value_mld"]), r["note"],
          r["source_name"], r["source_url"]) for r in demand])
    con.executemany(
        "INSERT INTO rainfall_normal VALUES (?,?,?,?,?,?)",
        [(r["month"], MONTH_NO[r["month"]], float(r["normal_rainfall_mm"]),
          r["period"], r["source_name"], r["source_url"]) for r in rain])
    con.executemany(
        "INSERT INTO lake_levels VALUES (?,?,?,?,?,?,?)",
        [(r["water_body"], r["metric"], float(r["value"]), r["unit"],
          r["note"], r["source_name"], r["source_url"]) for r in lake])
    con.commit()

    for table in ["supply_sources", "demand_capacity",
                  "rainfall_normal", "lake_levels"]:
        n = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        print(f"{table}: {n} rows")
    total = con.execute(
        "SELECT SUM(supply_mld) FROM supply_sources").fetchone()[0]
    print(f"Total supply check: {total:.0f} MLD (expected 475)")
    assert total == 475
    con.close()
    print(f"Database ban gayi: {DB_PATH.name} (repo mein nahi jaati)")


if __name__ == "__main__":
    main()
