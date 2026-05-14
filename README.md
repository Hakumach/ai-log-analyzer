# AI Log Analyzer

An AI-powered cybersecurity log analysis API built with FastAPI and Python.

This tool analyzes security logs, detects suspicious activity patterns, and returns automated risk assessments and recommendations.

---

## Features

- Analyze cybersecurity logs
- Detect suspicious login activity
- Risk level classification
- Automated security recommendations
- REST API endpoints
- Interactive Swagger/OpenAPI documentation

---

## Tech Stack

- Python
- FastAPI
- Uvicorn
- Pydantic

---

## Project Structure

```text
ai-log-analyzer/
│
├── app/
│   ├── main.py
│   └── analyzer.py
│
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/ai-log-analyzer.git
```

Navigate into the project:

```bash
cd ai-log-analyzer
```

Create virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the API

```bash
python -m uvicorn app.main:app --reload
```

---

## API Documentation

Open Swagger docs:

```text
http://127.0.0.1:8000/docs
```

---

## Example Request

```json
{
  "logs": "Failed login from 192.168.1.10 multiple times"
}
```

---

## Example Response

```json
{
  "risk_level": "Medium",
  "summary": "Multiple failed login attempts detected.",
  "recommendation": "Investigate possible brute-force attempts."
}
```

---

## Future Improvements

- OpenAI-powered log analysis
- Threat intelligence integration
- Database storage
- Authentication
- Cloud deployment
- SIEM integration
- Dashboard and analytics

---

## Author

Amir Brad
