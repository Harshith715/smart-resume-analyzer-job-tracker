from PyPDF2 import PdfReader
import re
import os
import sqlite3



# -----------------------------
# Read Resume PDF
# -----------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

resume_path = os.path.join(BASE_DIR, "resumes", "My new resume.pdf")

reader = PdfReader(resume_path)

text = ""

for page in reader.pages:
    text += page.extract_text()

# -----------------------------
# Extract Email
# -----------------------------

email = re.findall(
    r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    text
)

email = email[0] if email else "Not Found"

# -----------------------------
# Extract Phone Number
# -----------------------------

phone = re.findall(r"\d{10}", text)

phone = phone[0] if phone else "Not Found"

# -----------------------------
# Extract Skills
# -----------------------------

skills_list = [
    "Python",
    "Java",
    "SQL",
    "React",
    "HTML",
    "CSS",
    "JavaScript",
    "SQLite",
    "Data Analysis"
]

found_skills = []

for skill in skills_list:

    if skill.lower() in text.lower():
        found_skills.append(skill)

skills = ", ".join(found_skills)

# -----------------------------
# Extract Name
# -----------------------------

lines = text.split("\n")

name = lines[0] if lines else "Unknown"

# -----------------------------
# Education
# -----------------------------

education = "B.Tech"

# -----------------------------
# Store into SQLite Database
# -----------------------------

db_path = os.path.join(BASE_DIR, "database", "resumetracker.db")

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
    education
))

con.commit()

print("Resume data stored successfully")

con.close()

# -----------------------------
# Display Extracted Data
# -----------------------------

print("\nEXTRACTED DATA\n")

print("Name:", name)
print("Email:", email)
print("Phone:", phone)
print("Skills:", skills)
print("Education:", education)