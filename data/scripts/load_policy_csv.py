"""
OWNER: C.  Load grievance_category_master.csv + department_directory.csv into Postgres.
CSVs start with a UTF-8 BOM: always read with encoding="utf-8-sig".
Run after A's 001_schema.sql.
"""
import csv, pathlib

RAW = pathlib.Path(__file__).resolve().parents[1] / "raw"


def read_csv(name: str) -> list[dict]:
    with open(RAW / name, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


if __name__ == "__main__":
    cats = read_csv("grievance_category_master.csv")
    deps = read_csv("department_directory.csv")
    print(f"{len(cats)} categories, {len(deps)} departments  (TODO: insert into DB)")
