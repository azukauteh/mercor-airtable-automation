
"""
Validation script for checking linked records in Airtable for a given applicant.

This script queries multiple Airtable tables to verify the presence of records linked to a specific
Applicant ID. It checks tables such as Personal Details, Work Experience, and Salary Preferences,
ensuring that the specified applicant has associated data in each table. The script uses the
`airtable_client` module to interact with Airtable and handles errors gracefully.

Usage:
    python validate_applicant.py

The script uses a predefined `TEST_APPLICANT_ID` for validation. This can be modified as needed.
"""

import os
from src.airtable_client import get_records


# Predefined Applicant ID for testing purposes
TEST_APPLICANT_ID = "recjzOUw8X4cPbB7U"

def validate_linked_records(applicant_id):
    """
    Validates the existence of linked records for an applicant across multiple Airtable tables.

    Args:
        applicant_id (str): The Airtable record ID of the applicant to validate.

    The function checks specified tables (Personal Details, Work Experience, Salary Preferences)
    for records linked to the provided `applicant_id`. It prints the results of each query,
    indicating whether linked records were found or if an error occurred.
    """
    print(f"🔍 Validating links for Applicant ID: {applicant_id}\n")

    # Dictionary mapping table names to the field used for filtering
    tables = {
        "Personal Details": "Applicant",
        "Work Experience": "Applicant",
        "Salary Preferences": "Applicant"
    }

    for table, field in tables.items():
        print(f"📁 Checking table: {table}")
        try:
            # Query Airtable for records where the specified field matches the applicant_id
            records = get_records(table, f"{field}='{applicant_id}'")
            if records:
                print(f"✅ Found {len(records)} linked record(s) in '{table}'\n")
            else:
                print(f"⚠️ No linked records found in '{table}' for field '{field}'\n")
        except Exception as e:
            # Handle and report any errors during the query
            print(f"❌ Error querying '{table}': {e}\n")

if __name__ == "__main__":
    # Execute the validation for the test applicant ID
    validate_linked_records(TEST_APPLICANT_ID)