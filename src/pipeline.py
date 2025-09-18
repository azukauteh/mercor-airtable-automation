
"""
Pipeline script for processing Mercor applicant data through a series of steps.

This script defines a pipeline that processes applicant data identified by an Airtable record ID.
It supports multiple processing steps (compress, enrich, shortlist, decompress) that are executed
in the order specified via command-line arguments. Each step is implemented in a separate module
and is mapped to a corresponding function in the `step_map` dictionary.

Usage:
    python pipeline.py --id <applicant_id> [--steps <step1> <step2> ...]

Example:
    python pipeline.py --id ABC123 --steps compress enrich shortlist
"""

import argparse
from compress_json import compress
from enrich_llm import enrich
from shortlist import shortlist
from decompress_json import decompress
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Dictionary mapping step names to their respective functions
step_map = {
    "compress": compress,
    "enrich": enrich,
    "shortlist": shortlist,
    "decompress": decompress
}

def run_pipeline(applicant_id, steps):
    """
    Executes the specified pipeline steps for a given applicant.

    Args:
        applicant_id (str): The Airtable record ID of the applicant.
        steps (list): List of step names to execute in order.

    For each step, the corresponding function from `step_map` is called with the
    `applicant_id`. If a step is not found in `step_map`, a warning is printed.
    """
    for step in steps:
        func = step_map.get(step)
        if func:
            print(f"🔧 Running {step} for {applicant_id}...")
            func(applicant_id)
        else:
            print(f"⚠️ Unknown step: {step}")

if __name__ == "__main__":
    # Set up command-line argument parsing
    parser = argparse.ArgumentParser(description="Run Mercor applicant pipeline")
    parser.add_argument("--id", required=True, help="Airtable record ID of the applicant")
    parser.add_argument("--steps", nargs="+", default=["compress", "enrich", "shortlist", "decompress"],
                        help="Steps to run: compress enrich shortlist decompress")
    args = parser.parse_args()

    # Run the pipeline with provided arguments
    run_pipeline(args.id, args.steps)