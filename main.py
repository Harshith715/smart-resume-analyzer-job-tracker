from fastapi import FastAPI
import sqlite3
import os
from pydantic import BaseModel
from fastapi import UploadFile, File
from PyPDF2 import PdfReader
import re


# Create FastAPI app
app = FastAPI()

# Database Path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

db_path = os.path.join(BASE_DIR, "database", "resumetracker.db")

# -----------------------------------
# Home Route
# -----------------------------------

@app.get("/")
def home():

    return {
        "message": "Smart Resume Analyzer API Running Successfully"
    }

# -----------------------------------
# View All Candidates
# -----------------------------------

@app.get("/candidates")
def view_candidates():

    con = sqlite3.connect(db_path)

    x = con.cursor()

    x.execute("SELECT * FROM candidates")

    data = x.fetchall()

    con.close()

    return {
        "candidates": data
    }

# -----------------------------------
# Search Candidate by Skill
# -----------------------------------

@app.get("/search/{skill}")
def search_candidate(skill: str):

    con = sqlite3.connect(db_path)

    x = con.cursor()

    x.execute(
        "SELECT * FROM candidates WHERE skills LIKE ?",
        ('%' + skill + '%',)
    )

    data = x.fetchall()

    con.close()

    return {
        "search_skill": skill,
        "results": data
    }
    


# -----------------------------------
# Pydantic Model
# -----------------------------------

class JobApplication(BaseModel):

    company: str
    role: str
    status: str
    interview_date: str

# -----------------------------------
# Add Job Application API
# -----------------------------------

@app.post("/add-job")
def add_job(job: JobApplication):

    con = sqlite3.connect(db_path)

    x = con.cursor()

    x.execute("""
    INSERT INTO applications(company, role, status, interview_date)
    VALUES(?,?,?,?)
    """, (
        job.company,
        job.role,
        job.status,
        job.interview_date
    ))

    con.commit()

    con.close()

    return {
        "message": "Job application added successfully"
    }

# -----------------------------------
# View All Applications
# -----------------------------------

@app.get("/applications")
def view_applications():

    con = sqlite3.connect(db_path)

    x = con.cursor()

    x.execute("SELECT * FROM applications")

    data = x.fetchall()

    con.close()

    return {
        "applications": data
    }
    
# -----------------------------------
# Upload Resume API
# -----------------------------------

@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):

    # Save uploaded file
    resume_path = os.path.join(BASE_DIR, "resumes", file.filename)

    with open(resume_path, "wb") as f:

        content = await file.read()

        f.write(content)

    # -----------------------------------
    # Read PDF
    # -----------------------------------

    reader = PdfReader(resume_path)

    text = ""

    for page in reader.pages:

        text += page.extract_text()

    # -----------------------------------
    # Extract Email
    # -----------------------------------

    email = re.findall(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    email = email[0] if email else "Not Found"

    # -----------------------------------
    # Extract Phone
    # -----------------------------------

    phone = re.findall(r"\d{10}", text)

    phone = phone[0] if phone else "Not Found"

    # -----------------------------------
    # Skills Detection
    # -----------------------------------

    skills_list = [
        "Python",
        "Java",
        "SQL",
        "React",
        "HTML",
        "CSS",
        "JavaScript",
        "SQLite",
        "FastAPI"
    ]

    found_skills = []

    for skill in skills_list:

        if skill.lower() in text.lower():

            found_skills.append(skill)

    skills = ", ".join(found_skills)

    # -----------------------------------
    # Extract Name
    # -----------------------------------

    lines = text.split("\n")

    name = lines[0] if lines else "Unknown"

    # -----------------------------------
    # Store in Database
    # -----------------------------------

    con = sqlite3.connect(db_path)

    x = con.cursor()

    x.execute("""
    INSERT INTO candidates(name, email, phone, skills, education)
    VALUES(?,?,?,?,?)
    """, (
        name,
        email,
        phone,
        skills,
        "B.Tech"
    ))

    con.commit()

    con.close()

    return {
        "message": "Resume uploaded and parsed successfully",
        "candidate_name": name,
        "email": email,
        "phone": phone,
        "skills": found_skills
    }

# -----------------------------------
# Resume Ranking API
# -----------------------------------

@app.get("/rank-candidates")
def rank_candidates(required_skills: str):

    # Convert required skills into list
    required = [
        skill.strip().lower()
        for skill in required_skills.split(",")
    ]

    con = sqlite3.connect(db_path)

    x = con.cursor()

    x.execute("SELECT id, name, skills FROM candidates")

    data = x.fetchall()

    ranked_candidates = []

    for candidate in data:

        candidate_id = candidate[0]

        name = candidate[1]

        skills = candidate[2]

        candidate_skills = [
            s.strip().lower()
            for s in skills.split(",")
        ]

        matched = 0

        for skill in required:

            if skill in candidate_skills:

                matched += 1

        score = (matched / len(required)) * 100

        ranked_candidates.append({
            "candidate_id": candidate_id,
            "name": name,
            "matched_skills": matched,
            "score_percentage": round(score, 2)
        })

    # Sort descending by score
    ranked_candidates.sort(
        key=lambda x: x["score_percentage"],
        reverse=True
    )

    con.close()

    return {
        "required_skills": required,
        "ranking": ranked_candidates
    }