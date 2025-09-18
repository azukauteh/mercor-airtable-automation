import json
from airtable_client import update_record, create_record, get_records

def decompress(applicant_id):
    """
    Decompresses a JSON blob stored in the Applicants table and upserts child records
    into Personal Details, Salary Preferences, and Work Experience tables.

    Parameters:
        applicant_id (str): Airtable record ID of the applicant.

    Workflow:
        1. Fetch compressed JSON from Applicants.
        2. Parse and upsert Personal Details and Salary Preferences (one-to-one).
        3. Create new Work Experience records (one-to-many).

    Notes:
        - Existing Work Experience records are not deleted or updated.
        - Assumes JSON structure matches compression format.
        - Requires linked fields to be configured in Airtable.

    Raises:
        KeyError: If expected fields are missing in JSON.
        IndexError: If no matching applicant record is found.
    """
    applicant = get_records("Applicants", f"RECORD_ID()='{applicant_id}'")[0]
    data = json.loads(applicant["fields"]["Compressed JSON"])

    update_record("Personal Details", applicant_id, {
        "Full Name": data["personal"]["name"],
        "Location": data["personal"]["location"],
        "Email": data["personal"]["email"],
        "LinkedIn": data["personal"]["linkedin"],
        "Applicant ID": [applicant_id]
    })

    update_record("Salary Preferences", applicant_id, {
        "Preferred Rate": data["salary"]["rate"],
        "Currency": data["salary"]["currency"],
        "Availability": data["salary"]["availability"],
        "Applicant ID": [applicant_id]
    })

    for exp in data["experience"]:
        create_record("Work Experience", {
            "Company": exp["company"],
            "Title": exp["title"],
            "Applicant ID": [applicant_id]
        })

if __name__ == "__main__":
    decompress("recIDzhOhrr28YhP0")  # Replace with actual record ID
