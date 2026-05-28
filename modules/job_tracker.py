import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

db_path = os.path.join(BASE_DIR, "database", "resumetracker.db")

con = sqlite3.connect(db_path)

# Create cursor
x = con.cursor()

# Input application details
company = input("Enter company name: ")
role = input("Enter job role: ")
status = input("Enter application status: ")
interview_date = input("Enter interview date: ")

# Insert into applications table
x.execute("""
INSERT INTO applications(company, role, status, interview_date)
VALUES(?,?,?,?)
""", (
    company,
    role,
    status,
    interview_date
))

# Save changes
con.commit()

print("\nJob application added successfully")

# Display stored applications
print("\nAPPLICATION RECORDS:\n")

x.execute("SELECT * FROM applications")

data = x.fetchall()

for row in data:
    print(row)

# Close database
con.close()