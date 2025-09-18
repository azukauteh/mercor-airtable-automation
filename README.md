│   ├──
```markdown
# Mercor Airtable Automation System

This system automates contractor application processing using Airtable and Python. It compresses multi-table form data into JSON, evaluates candidates, and enriches profiles using an LLM.

## 🔧 Features

- 🧾 Multi-table form flow via Airtable
- 🐍 JSON compression/decompression
- ✅ Auto-shortlisting based on rules
- 🤖 LLM-powered enrichment and scoring
- 🔐 Secure config via `.env`
- 🧪 Validation scripts for schema and access


## 🧱 Project Structure

```bash
mercor-airtable-automation/
├── src/
│   ├── __init__.py
│   ├── pipeline.py
│   ├── airtable_client.py
│   ├── compress_json.py
│   ├── decompress_json.py
│   ├── shortlist.py
│   ├── enrich_llm.py
│   └── utils/
│       ├── __init__.py
│       ├── validators.py
│       └── prompts.py
├── tests/
│   ├── __init__.py
│   ├── test_airtable_access.py
│   ├── validate_links.py
│   └── test_compression.py
├── .env.example
├── requirements.txt
├── README.md
└── LICENSE
```

## 🗃️ Airtable Schema

| Table               | Description                                  |
|---------------------|----------------------------------------------|
| `Applicants`        | Central record, stores JSON and LLM outputs  |
| `Personal Details`  | One-to-one child                             |
| `Work Experience`   | One-to-many child                            |
| `Salary Preferences`| One-to-one child                             |
| `Shortlisted Leads` | Auto-created if rules match                  |

All child tables link to `Applicants` via a linked `Applicant` field.

## 📂 Scripts

| Script               | Purpose                                      |
|----------------------|----------------------------------------------|
| `compress_json.py`   | Builds and writes JSON from child tables     |
| `decompress_json.py` | Upserts child records from JSON              |
| `shortlist.py`       | Evaluates rules and creates shortlist record |
| `enrich_llm.py`      | Sends JSON to LLM and writes outputs         |
| `pipeline.py`        | Orchestrates multi-step execution            |

## ⚙️ Setup

1. Clone the repo
2. Create `.env` file:
   ```env
   AIRTABLE_API_KEY=your_key
   BASE_ID=your_base_id
   OPENAI_API_KEY=your_openai_key
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Usage

Run the full pipeline:

```bash
python src/pipeline.py --id recXXXXXX --steps compress enrich shortlist
```

Run individual steps:

```bash
python src/compress_json.py
python src/shortlist.py
```

## 🧪 Validation

Test Airtable access:

```bash
python tests/test_airtable_access.py
```

Validate linked records:

```bash
python tests/validate_links.py
```

## 🧱 Extending

- Add new rules in `shortlist.py`
- Modify LLM prompt in `utils/prompts.py`
- Add new child tables and update compression logic

```

🧰 Core Tools & Libraries

### 🔧 Tools and Libraries
The Mercor Airtable Automation System relies on the following tools and libraries:

| **Tool / Library**                | **Purpose**                                      | **Badge**                                                                 |
|-----------------------------------|--------------------------------------------------|---------------------------------------------------------------------------|
| **Python 3.9+**                   | Main programming language                        | [![Python](https://img.shields.io/badge/Python-3.9+-3776AB?logo=python&logoColor=white)](https://www.python.org) |
| **Airtable API**                  | Data backend for forms and records               | [![Airtable](https://img.shields.io/badge/Airtable-API-18BFFF?logo=airtable&logoColor=white)](https://airtable.com/developers) |
| **OpenAI API**                    | LLM enrichment and scoring                       | [![OpenAI](https://img.shields.io/badge/OpenAI-API-412991?logo=openai&logoColor=white)](https://platform.openai.com/docs) |
| **requests**                      | HTTP client for Airtable and OpenAI calls       | [![Requests](https://img.shields.io/badge/Requests-2.31+-green?logo=python&logoColor=white)](https://requests.readthedocs.io) |
| **python-dotenv**                 | Loads secrets from `.env` securely               | [![python-dotenv](https://img.shields.io/badge/python--dotenv-0.21+-yellow?logo=python&logoColor=white)](https://github.com/theskumar/python-dotenv) |
| **argparse**                      | CLI argument parsing for `pipeline.py`           | [![argparse](https://img.shields.io/badge/argparse-Python_StdLib-3776AB?logo=python&logoColor=white)](https://docs.python.org/3/library/argparse.html) |
| **json**                          | Compression and serialization of records         | [![json](https://img.shields.io/badge/json-Python_StdLib-3776AB?logo=python&logoColor=white)](https://docs.python.org/3/library/json.html) |
| **time / retry logic**            | Rate limiting and exponential backoff            | [![time/retry](https://img.shields.io/badge/time/retry-Python_StdLib-3776AB?logo=python&logoColor=white)](https://docs.python.org/3/library/time.html) |
---

## 🧪 Validation & Testing

| Script / Tool              | Purpose                                      |
|----------------------------|----------------------------------------------|
| `test_airtable_access.py`  | Confirms token and base access               |
| `validate_links.py`        | Checks child tables for broken links         |
| `test_compression.py`      | Validates JSON structure and field mapping   |

---

## 📂 Project Structure Tools

| Tool / Convention          | Purpose                                      |
|----------------------------|----------------------------------------------|
| `src/` folder              | Modular separation of core logic             |
| `utils/` submodule         | Shared prompts and validators                |
| `tests/` folder            | Validation and audit scripts                 |
| `.env.example`             | Contributor onboarding                      |
| `README.md`                | Documentation and usage guide                |

---

## 🧠 LLM Integration

| Component                  | Purpose                                      |
|----------------------------|----------------------------------------------|
| `enrich_llm.py`            | Sends JSON to GPT-4                          |
| `utils/prompts.py`         | Stores prompt templates and scoring logic    |
| `OPENAI_API_KEY`           | Authenticates LLM calls                      |

---

## 🛠 CLI Orchestration

| Script                     | Purpose                                      |
|----------------------------|----------------------------------------------|
| `pipeline.py`              | Runs multi-step flow via CLI                 |
| `argparse`                 | Parses `--id` and `--steps` flags            |

---

