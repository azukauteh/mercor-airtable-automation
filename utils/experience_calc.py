# utils/experience_calc.py
"""
Utility module for calculating total years of work experience from a list of experience periods.

This module provides a function to compute the total years of experience, accounting for overlapping
periods. It processes a list of experience entries, each containing start and end dates, and returns
the total duration in years, rounded to one decimal place.
"""

from datetime import datetime

def calculate_total_years(experience_list):
    """
    Calculates total years of experience, merging overlapping periods.

    Args:
        experience_list (List[dict]): A list of dictionaries, where each dictionary represents
            a work experience entry with "Start" and "End" keys in YYYY-MM-DD format (e.g., "2020-01-15").

    Returns:
        float: Total years of experience, rounded to 1 decimal place. Returns 0.0 if no valid
            periods are provided or if errors occur in all entries.

    The function handles invalid entries (missing keys or incorrect date formats) by skipping them.
    Overlapping periods are merged to avoid double-counting, and the total duration is calculated
    by summing the days in non-overlapping periods and converting to years.
    """
    ranges = []
    for exp in experience_list:
        try:
            # Parse start and end dates from the experience entry
            start = datetime.strptime(exp["Start"], "%Y-%m-%d")
            end = datetime.strptime(exp["End"], "%Y-%m-%d")
            ranges.append((start, end))
        except (KeyError, ValueError):
            # Skip entries with missing keys or invalid date formats
            continue

    if not ranges:
        # Return 0.0 if no valid date ranges were found
        return 0.0

    # Sort ranges by start date to prepare for merging
    ranges.sort()
    merged = []
    for start, end in ranges:
        if not merged or start > merged[-1][1]:
            # Add non-overlapping range directly
            merged.append((start, end))
        else:
            # Merge overlapping range by updating the end date if necessary
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))

    # Calculate total days by summing the duration of merged ranges
    total_days = sum((end - start).days for start, end in merged)
    # Convert days to years and round to 1 decimal place
    return round(total_days / 365, 1)