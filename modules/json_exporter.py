import sqlite3
import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

db_path = os.path.join(BASE_DIR, "database", "resumetracker.db")

con = sqlite3.connect(db_path)

x=con.cursor()

x.execute("select * from candidates")

data=x.fetchall()

candidates_list=[]

for i in data:
    candidate={
        "id":i[0],
        "name":i[1],
        "email":i[2],
        "phone":i[3],
        "skills":i[4],
        "education":i[5]
    }
    candidates_list.append(candidate)

export_path = os.path.join(BASE_DIR, "exports", "candidates.json")

with open(export_path, "w") as f:
    json.dump(candidates_list,f,indent=4)

print("candidates data exported to candidates.json successfully")

con.close()

