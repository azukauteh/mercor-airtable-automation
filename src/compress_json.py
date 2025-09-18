import json
from airtable_client import get_records, update_record

def compress(applicant_id):
    personal = get_records("Personal Details", f"Applicant='{applicant_id}'")[0]["fields"]
    experience = [r["fields"] for r in get_records("Work Experience", f"Applicant ID='{applicant_id}'")]
    salary = get_records("Salary Preferences", f"Applicant ID='{applicant_id}'")[0]["fields"]

    compressed = {
        "personal": {
            "name": personal.get("Full Name"),
            "location": personal.get("Location"),
            "email": personal.get("Email"),
            "linkedin": personal.get("LinkedIn")
        },
        "experience": experience,
        "salary": {
            "rate": salary.get("Preferred Rate"),
            "currency": salary.get("Currency"),
            "availability": salary.get("Availability")
        }
    }

    update_record("Applicants", applicant_id, {"Compressed JSON": json.dumps(compressed)})

if __name__ == "__main__":
    compress("recIDzhOhrr28YhP0")  
