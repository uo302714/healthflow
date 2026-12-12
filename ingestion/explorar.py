from pathlib import Path
import duckdb

CSV_DIR = Path(__file__).resolve().parent.parent / "data" / "raw" / "csv"

con = duckdb.connect()
for tabla in ["patients", "encounters", "conditions", "observations"]:
    ruta = (CSV_DIR / f"{tabla}.csv").as_posix()
    n = con.sql(f"SELECT COUNT(*) FROM '{ruta}'").fetchall()[0][0]
    print(f"{tabla}: {n:,} filas")

encuentros = (CSV_DIR / "encounters.csv").as_posix()
print(con.sql(f"""
    SELECT ENCOUNTERCLASS, COUNT(*) AS n
    FROM '{encuentros}'
    GROUP BY 1 ORDER BY n DESC
"""))