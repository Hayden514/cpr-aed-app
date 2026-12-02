# CPR and AED Emergency Response Web Application

CSCI 480 Capstone I project.

## Project Goal

Build a web application that helps users locate Automated External Defibrillator (AED) devices and access step-by-step CPR guidance during an emergency.

## Current Implementation

- Flask backend serving the web interface and AED API.
- SQLite database; the current development database contains 17 AED location records.
- Interactive map using Leaflet and OpenStreetMap.
- AED records displayed in a list, with map markers for records containing valid coordinates.
- Location detail popups displaying AED location information, access hours, access restrictions, and operational status.
- Empty-database handling to prevent fabricated AED locations from being displayed.
- Five-step CPR guidance with Previous and Next navigation.
- Automated tests covering the API and web routes.

## AED Data and Verification Notes

The current development environment's local database contains 17 AED records. A fresh clone does not include these records automatically; see the database setup instructions below.

Some coordinates represent building-level references rather than the exact physical locations of AED devices.

Official access-hour information has been documented for 4 of the 17 records. Access hours for the remaining records have not been confirmed.

AED operational status is marked "Not confirmed" where device-level operational verification has not been established.

Users should not assume that every listed AED is currently accessible or operational.

## Technology Stack

- Python
- Flask
- SQLite
- HTML, CSS, and JavaScript
- Leaflet
- OpenStreetMap
- pytest

## Setup

### 1. Clone the repository

Clone the project repository and enter the project directory.

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Initialize the database

```bash
python database/init_db.py
```

The initialization script creates the AED table with the current database schema. It also adds missing columns to an existing older schema without deleting existing AED records.

Note: Database initialization creates the table structure but does not import the project's 17 AED records. The AED CSV dataset must be obtained separately when setting up a fresh environment.

If you have obtained an authorized copy of the AED CSV dataset, place it at `database/aed_locations.csv` and run:

```bash
python database/import_aed_data.py
```

To import the CSV into a database at a different path, use:

```bash
python database/import_aed_data.py --database path/to/database.db
```

The CSV dataset is not included in this public repository because permission to redistribute the extracted data has not yet been confirmed. Do not publish or redistribute the dataset without the required authorization.

### 5. Start the application

```bash
python app.py
```

### 6. Open the application

Open the following address in a web browser:

http://127.0.0.1:5000

## Running Tests

With the virtual environment activated, run:

```bash
python -m pytest
```

## Current Limitations

- Some AED coordinates are building-level references, not exact device locations.
- Access hours are not confirmed for every AED location.
- Device-level operational status has not been confirmed for all records.
- Internet access is required to load the external map library and OpenStreetMap tiles.

## Safety Note

This prototype is for development and demonstration. It is not a substitute for emergency services or certified CPR training.

In an emergency, call 911 and follow the dispatcher's instructions.
