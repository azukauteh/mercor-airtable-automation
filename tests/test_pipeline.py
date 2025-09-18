# tests/test_pipeline.py

from utils.experience_calc import calculate_total_years

def test_non_overlapping_experience():
    data = [
        {"Start": "2020-01-01", "End": "2021-01-01"},
        {"Start": "2021-02-01", "End": "2022-02-01"}
    ]
    assert calculate_total_years(data) == 2.0

def test_overlapping_experience():
    data = [
        {"Start": "2020-01-01", "End": "2021-06-01"},
        {"Start": "2021-01-01", "End": "2022-01-01"}
    ]
    assert calculate_total_years(data) == 2.0  # Overlap merged

def test_malformed_dates():
    data = [
        {"Start": "2020-01-01", "End": "2021-01-01"},
        {"Start": "bad-date", "End": "2022-01-01"}
    ]
    assert calculate_total_years(data) == 1.0  # Skips malformed

def test_empty_experience():
    assert calculate_total_years([]) == 0.0

# Future tests:
# - test_parse_llm_output()
# - test_shortlist_rules()
# - test_compression_structure()
