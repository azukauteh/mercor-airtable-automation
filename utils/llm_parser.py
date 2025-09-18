
def parse_llm_output(text):
    """
    Parses the structured output from an LLM response into usable fields.

    Expected input format:
        Summary: <summary text>
        Score: <integer 1–10>
        Issues: <optional line>
        • <follow-up question 1>
        • <follow-up question 2>
        • <follow-up question 3>

    Parameters:
        text (str): Raw string response from the LLM.

    Returns:
        dict: {
            "summary": str,         # Applicant summary (≤ 75 words)
            "score": int,           # Quality score from 1–10
            "follow_ups": List[str] # Follow-up questions (max 3)
        }

    Raises:
        ValueError: If score is not an integer or fields are missing.
    """
    lines = text.strip().split("\n")
    summary = lines[0].replace("Summary:", "").strip()
    score = int(lines[1].replace("Score:", "").strip())
    follow_ups = [line.strip("• ").strip() for line in lines if line.startswith("•")]
    return {
        "summary": summary,
        "score": score,
        "follow_ups": follow_ups
    }
