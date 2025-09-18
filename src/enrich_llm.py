import os
import json
import time
import openai
from airtable_client import update_record, get_records
from utils.llm_parser import parse_llm_output
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def enrich(applicant_id):
    """
    Sends a compressed applicant profile to GPT-4 for enrichment and updates
    the Airtable record with structured insights.

    Parameters:
        applicant_id (str): Airtable record ID of the applicant.

    Workflow:
        1. Fetch compressed JSON from Applicants.
        2. Send prompt to GPT-4 for summary, score, gaps, and follow-ups.
        3. Parse LLM output using custom parser.
        4. Update Airtable with:
            - LLM Summary
            - LLM Score
            - LLM Follow-Ups

    Notes:
        - Retries up to 3 times on failure.
        - Uses exponential backoff for resilience.
        - Assumes output format matches parser expectations.
    """
    applicant = get_records("Applicants", f"RECORD_ID()='{applicant_id}'")[0]
    data = json.loads(applicant["fields"]["Compressed JSON"])

    prompt = f"""
You are a recruiting analyst. Given this JSON applicant profile, do four things:
1. Provide a concise 75-word summary.
2. Rate overall candidate quality from 1-10.
3. List any data gaps or inconsistencies.
4. Suggest up to three follow-up questions.

JSON:
{json.dumps(data)}
"""

    for attempt in range(3):
        try:
            response = openai.ChatCompletion.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=500
            )
            parsed = parse_llm_output(response["choices"][0]["message"]["content"])
            update_record("Applicants", applicant_id, {
                "LLM Summary": parsed["summary"],
                "LLM Score": parsed["score"],
                "LLM Follow-Ups": "\n".join(parsed["follow_ups"])
            })
            print(f"Enrichment complete for {applicant_id}")
            break
        except Exception as e:
            print(f"Attempt {attempt+1} failed: {e}")
            time.sleep(2 ** attempt)

if __name__ == "__main__":
    enrich("recjzOUw8X4cPbB7U")  
