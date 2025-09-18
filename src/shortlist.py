from airtable_client import create_record, get_records
from utils.experience_calc import calculate_total_years
import json
from datetime import datetime

def shortlist(applicant_id):
    """
    Evaluates an applicant's profile against predefined criteria and creates a
    record in the 'Shortlisted Leads' table if they qualify.

    Criteria:
        - Experience ≥ 4 years OR Tier-1 company match
        - Hourly rate ≤ $100
        - Availability ≥ 20 hours/week
        - Location in approved list

    Parameters:
        applicant_id (str): Airtable record ID of the applicant.

    Workflow:
        1. Fetch compressed JSON from Applicants.
        2. Parse experience, salary, and location.
        3. Apply rules and create a Shortlisted Lead if matched.

    Airtable Output:
        - Applicant (linked)
        - Compressed JSON
        - Score Reason
        - Created At (UTC timestamp)
    """
    applicant = get_records("Applicants", f"RECORD_ID()='{applicant_id}'")[0]
    data = json.loads(applicant["fields"]["Compressed JSON"])

    experience_years = calculate_total_years(data["experience"])
    tier1 = any(e["company"] in ["Google", "Meta", "OpenAI"] for e in data["experience"])
    location_ok = data["personal"]["location"] in ["US", "Canada", "UK", "Germany", "India"]
    rate_ok = data["salary"]["rate"] <= 100
    availability_ok = data["salary"]["availability"] >= 20

    if (experience_years >= 4 or tier1) and rate_ok and availability_ok and location_ok:
        reason = f"{experience_years} yrs experience, Tier-1 match, rate ${data['salary']['rate']}/hr, location OK"
        create_record("Shortlisted Leads", {
            "Applicant": [applicant_id],
            "Compressed JSON": json.dumps(data),
            "Score Reason": reason,
            "Created At": datetime.utcnow().isoformat()
        })

if __name__ == "__main__":
    shortlist("recjzOUw8X4cPbB7U")  # Replace with actual record ID
