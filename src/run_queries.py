"""Module 3 — sql/queries.sql ki har query chalakar docs/sql-results.md banao.

Pehle python3 src/build_db.py chalao (db na ho to ye khud bana lega).
Run: python3 src/run_queries.py
"""
import pathlib
import re
import sqlite3
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "bhopal_water.db"


def main():
    if not DB_PATH.exists():
        subprocess.run([sys.executable, str(ROOT / "src" / "build_db.py")],
                       check=True)
    sql = (ROOT / "sql" / "queries.sql").read_text(encoding="utf-8")
    # "-- Qn. sawal" wale blocks mein baanto
    blocks = re.split(r"(?=-- Q\d+\.)", sql)
    con = sqlite3.connect(DB_PATH)
    out = ["# SQL Results (Module 3)", "",
           "`sql/queries.sql` ki queries `src/run_queries.py` se chalayi gayi.",
           "Har number Module 1 ke sourced CSVs se hai; 2030 wala BMC",
           "projection hai, measured figure nahi.", ""]
    count = 0
    for block in blocks:
        m = re.match(r"-- (Q\d+\..*)", block.strip())
        if not m:
            continue
        question = m.group(1).strip()
        statements = [s.strip() for s in block.split(";")
                      if "SELECT" in s.upper()]
        out += [f"## {question}", ""]
        for stmt in statements:
            clean = "\n".join(l for l in stmt.splitlines()
                              if not l.strip().startswith("--"))
            cur = con.execute(clean)
            cols = [d[0] for d in cur.description]
            rows = cur.fetchall()
            out.append("| " + " | ".join(cols) + " |")
            out.append("|" + "---|" * len(cols))
            for r in rows:
                out.append("| " + " | ".join(str(x) for x in r) + " |")
            out.append("")
            count += 1
    con.close()
    (ROOT / "docs" / "sql-results.md").write_text(
        "\n".join(out), encoding="utf-8")
    print(f"{count} queries chali, docs/sql-results.md ban gaya")


if __name__ == "__main__":
    main()
