# Smart Resume Analyzer & Job Tracker

## Project Overview

Smart Resume Analyzer & Job Tracker is a FastAPI-based backend application that automates resume analysis and candidate management.

The system allows users to:
- Upload resumes in PDF format
- Extract candidate information automatically
- Detect skills using keyword matching
- Store candidate details in SQLite database
- Search candidates by skills
- Rank candidates based on required skills
- Track job applications
- Export candidate data to JSON and XML

---

## Technologies Used

- Python
- FastAPI
- SQLite
- PyPDF2
- JSON
- XML
- Regex
- Pydantic

---

## Features

### Resume Upload API
Upload PDF resumes and automatically extract:
- Name
- Email
- Phone Number
- Skills

### Candidate Search
Search candidates using skill keywords.

### Resume Ranking System
Ranks candidates based on matching skills percentage.

### Job Application Tracker
Track:
- Company Name
- Role
- Status
- Interview Date

### Data Export
Export candidate data to:
- JSON
- XML

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Home API |
| GET | /candidates | View all candidates |
| GET | /search/{skill} | Search candidates by skill |
| POST | /add-job | Add job application |
| GET | /applications | View applications |
| POST | /upload-resume | Upload resume |
| GET | /rank-candidates | Rank candidates |

---

## Run Project

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start FastAPI Server

```bash
uvicorn main:app --reload
```

### Open Swagger UI

```text
http://127.0.0.1:8000/docs
```

---

## Future Improvements

- AI-based skill extraction
- Resume score prediction
- Authentication system
- Frontend dashboard
- Cloud deployment
- Email notifications

---

## Author

ALLA HARSHITH VARDHAN