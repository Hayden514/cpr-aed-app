import csv
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent / "aed_locations.db"
CSV_PATH = Path(__file__).resolve().parent / "aed_locations.csv"

EXPECTED_COLUMNS = [
    "id",
    "name",
    "address",
    "latitude",
    "longitude",
    "notes",
    "official_map_number",
    "building_code",
    "location_description",
    "coordinate_type",
    "verification_status",
    "public_access_status",
    "access_hours",
    "access_restrictions",
    "operational_status",
]


def import_aed_data(database_path=DATABASE_PATH):
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"CSV file not found: {CSV_PATH}")

    with CSV_PATH.open("r", newline="", encoding="utf-8-sig") as csv_file:
        reader = csv.DictReader(csv_file)

        if reader.fieldnames != EXPECTED_COLUMNS:
            raise ValueError(
                "CSV columns do not match the expected database fields."
            )

        rows = list(reader)

    if not rows:
        raise ValueError("CSV contains no AED records.")

    placeholders = ", ".join("?" for _ in EXPECTED_COLUMNS)
    columns_sql = ", ".join(EXPECTED_COLUMNS)

    update_columns = [
        column for column in EXPECTED_COLUMNS if column != "id"
    ]
    update_sql = ", ".join(
        f"{column} = excluded.{column}"
        for column in update_columns
    )

    insert_sql = f"""
        INSERT INTO aeds ({columns_sql})
        VALUES ({placeholders})
        ON CONFLICT(id) DO UPDATE SET {update_sql}
    """

    with sqlite3.connect(database_path) as conn:
        existing_columns = [
            row[1]
            for row in conn.execute("PRAGMA table_info(aeds)").fetchall()
        ]

        if existing_columns != EXPECTED_COLUMNS:
            raise ValueError(
                "Database schema does not match the expected AED fields. "
                "Run database/init_db.py first."
            )

        for row in rows:
            values = [row[column] for column in EXPECTED_COLUMNS]
            conn.execute(insert_sql, values)

        total = conn.execute(
            "SELECT COUNT(*) FROM aeds"
        ).fetchone()[0]

    print(f"Imported or updated {len(rows)} AED records.")
    print(f"Total AED records in database: {total}")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Import AED records from the CSV file."
    )
    parser.add_argument(
        "--database",
        type=Path,
        default=DATABASE_PATH,
        help="Path to the SQLite database.",
    )
    args = parser.parse_args()

    import_aed_data(args.database)
