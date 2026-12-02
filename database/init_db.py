
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).parent / "aed_locations.db"

# Additional fields needed by the current AED database schema.
ADDITIONAL_COLUMNS = (
    ("official_map_number", "INTEGER"),
    ("building_code", "TEXT"),
    ("location_description", "TEXT"),
    ("coordinate_type", "TEXT DEFAULT 'building_reference'"),
    (
        "verification_status",
        "TEXT DEFAULT 'officially_listed_pending_device_confirmation'",
    ),
    ("public_access_status", "TEXT DEFAULT 'unknown'"),
    ("access_hours", "TEXT NOT NULL DEFAULT 'Not confirmed'"),
    ("access_restrictions", "TEXT NOT NULL DEFAULT 'Not confirmed'"),
    ("operational_status", "TEXT NOT NULL DEFAULT 'Not confirmed'"),
)


def init_db(database_path=DATABASE_PATH):
    connection = sqlite3.connect(database_path)

    try:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS aeds (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                address TEXT NOT NULL,
                latitude REAL,
                longitude REAL,
                notes TEXT,
                official_map_number INTEGER,
                building_code TEXT,
                location_description TEXT,
                coordinate_type TEXT DEFAULT 'building_reference',
                verification_status TEXT DEFAULT
                    'officially_listed_pending_device_confirmation',
                public_access_status TEXT DEFAULT 'unknown',
                access_hours TEXT NOT NULL DEFAULT 'Not confirmed',
                access_restrictions TEXT NOT NULL DEFAULT 'Not confirmed',
                operational_status TEXT NOT NULL DEFAULT 'Not confirmed'
            )
            """
        )

        # Check whether an existing database needs schema updates.
        existing_columns = {
            row[1]
            for row in connection.execute("PRAGMA table_info(aeds)")
        }

        for column_name, definition in ADDITIONAL_COLUMNS:
            if column_name not in existing_columns:
                connection.execute(
                    f"ALTER TABLE aeds ADD COLUMN {column_name} {definition}"
                )

        connection.commit()
        print(f"Database initialized: {database_path}")

    finally:
        connection.close()


if __name__ == "__main__":
    init_db()
