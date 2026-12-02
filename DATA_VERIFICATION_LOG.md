# AED Data Verification Log

## Project
CSCI 480 — CPR and AED Emergency Response Web Application

## Dataset Under Test

- Source: UNC Asheville Environmental Health and Safety (EHS) AED listing
- Source PDF: https://cs.unca.edu/~zchen/picture/AED%20Map%20-%20UNC%20Asheville.pdf
- Structured dataset: `database/aed_locations.csv`
- Record count: 17
- Field count: 15

The project author confirmed that the retained source PDF is an
exact copy of the official EHS PDF.

## Completed Technical Verification

### 1. CSV Structure

Status: PASS

- CSV contains 17 records.
- CSV contains 15 columns.
- CSV field order matches the expected database schema.
- All 17 record IDs are unique.
- All 15 fields contain non-empty values in all 17 records.

Note: A non-empty value such as "Not confirmed" does not mean
that the underlying information has been verified.

### 2. Database Initialization and Import

Status: PASS

A separate temporary database was created at:

`/tmp/cpr_aed_import_test.db`

The database was initialized using `database/init_db.py`
and populated using `database/import_aed_data.py`.

Result:

- 17 records imported or updated.
- Total records in the temporary database: 17.
- The original local database was not used as the import target.

### 3. Field-by-Field Comparison

Status: PASS

The CSV was compared with the temporary database across all
15 fields and all 17 records.

Result:

- CSV records: 17
- Temporary database records: 17
- Existing local database records: 17
- Field-by-field comparison: PASS
- Difference count: 0

### 4. Preliminary Privacy Scan

Status: PRELIMINARY PASS

The automated scan found no matches for the selected patterns
for email addresses, phone numbers, or common security-sensitive
terms.

This was a limited automated scan, not a complete privacy,
security, or institutional review.

## Data Verification Limitations

The following items remain unverified:

- All 17 records have the status
  `officially_listed_pending_device_confirmation`.
- Operational status is "Not confirmed" for all 17 records.
- Official access-hour information is documented for 4 records.
- Accessibility hours are "Not confirmed" for 13 records.
- All 17 coordinate types are
  `user_supplied_location_reference`.
- Coordinates have not been independently verified as precise
  physical AED device locations.
- Public access status is "unknown" for all 17 records.
- Access to a building does not establish access to the specific
  room or area containing an AED.

## Pending Verification and Approval

- Confirm device locations and operational status with EHS.
- Confirm accessibility hours and restrictions for each location.
- Confirm whether the extracted dataset may be redistributed publicly.
- Confirm institutional requirements for publishing the source data.
- Review the dataset and its limitations with the project instructor
  or mentor.

## Reproducibility Conclusion

The CSV-to-SQLite initialization and import workflow has been
successfully tested using a separate temporary database.

This verifies technical data reconstruction from the CSV.
It does not independently verify the accuracy, current operational
status, physical location, public accessibility, or redistribution
permissions of the AED records.

### 5. CSV Cross-Check

Status: PASS

A separate read-only Python check was performed against
`database/aed_locations.csv`.

Results:

- Total records: 17
- Total fields: 15
- Unique record IDs: 17
- Accessibility-hour information recorded: 4 records
- Accessibility hours marked "Not confirmed": 13 records
- Operational status marked "Not confirmed": 17 records
- Coordinate type `user_supplied_location_reference`: 17 records
- Verification status `officially_listed_pending_device_confirmation`: 17 records
- Public access status `unknown`: 17 records

The results agree with the limitations documented above.

This cross-check confirms consistency of the CSV values.
It does not independently verify the real-world accuracy
of the AED information.
