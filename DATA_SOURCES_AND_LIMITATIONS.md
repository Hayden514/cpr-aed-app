# AED Data Sources and Limitations

## 1. Data Source

The AED dataset contains 17 records primarily derived from the
UNC Asheville Environmental Health and Safety (EHS) AED listing.

The original EHS PDF was retained by the project author.

Source URL:
https://cs.unca.edu/~zchen/picture/AED%20Map%20-%20UNC%20Asheville.pdf

The project author confirmed that the retained PDF is an exact copy
of the official EHS PDF.

## 2. Data Processing

The project stores AED records in a SQLite database.

The reproducible data workflow uses:

- `database/aed_locations.csv` as the structured data source.
- `database/init_db.py` to initialize the database schema.
- `database/import_aed_data.py` to import or update records.
- `database/aed_locations.db` as the local SQLite database.

The CSV contains 17 records and 15 fields.

A clean temporary SQLite database was initialized and populated
from the CSV. A field-by-field comparison confirmed that all 17
records and all 15 fields matched, with zero differences.

## 3. Verification Status

The dataset represents AED locations listed by the source.
Inclusion in the source list does not independently confirm that
a device is currently present, operational, or accessible.

The project preserves unconfirmed information as "Not confirmed"
rather than treating missing verification as confirmed information.

Current known limitations:

- Official access-hour information is documented for 4 of 17 records.
- Accessibility hours for the remaining 13 records are marked "Not confirmed".
- Operational status for all 17 records is not confirmed.
- All 17 records use the coordinate type `user_supplied_location_reference`.
  These coordinates have not been independently verified as the precise physical locations of AED devices.
- Building opening hours do not establish access to the specific
  room or area containing an AED.

## 4. Privacy and Redistribution

A preliminary automated scan found no email addresses, phone numbers,
or matches for the selected common security-sensitive terms.

This automated scan is not a complete privacy or security review.

Permission to redistribute the source data and the extracted dataset
publicly has not yet been confirmed.

Do not assume that the source PDF or extracted CSV may be publicly
redistributed until applicable permissions and institutional
requirements have been checked.

## 5. Reproducibility

To recreate the local database:

1. Create the Python environment and install project requirements.
2. Initialize the database using `database/init_db.py`.
3. Import the CSV using `database/import_aed_data.py`.
4. Verify that the database contains 17 AED records.

The project author tested the initialization and import workflow
using a separate temporary database. The original local database
was not used as the test target.

## 6. Future Work

- Confirm permission to redistribute the extracted AED dataset.
- Verify AED device locations and operational status with EHS.
- Confirm public access hours and restrictions for each location.
- Record future verification dates and sources.

## 7. GitHub Repository Distribution Status

The project repository is publicly accessible on GitHub:

https://github.com/Hayden514/cpr-aed-app

The local AED CSV dataset has not been committed to the public
repository because permission to redistribute the extracted data
has not yet been confirmed.

The local database file is excluded from Git tracking.

The CSV-to-SQLite import workflow has been tested locally using
a separate temporary database. However, a fresh GitHub clone
cannot automatically reconstruct the 17 AED records until an
approved data distribution method is established.

Do not publish the extracted CSV dataset until the applicable
redistribution permissions and institutional requirements
have been confirmed.
