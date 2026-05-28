import sqlite3
import xml.etree.ElementTree as ET
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

db_path = os.path.join(BASE_DIR, "database", "resumetracker.db")

con = sqlite3.connect(db_path)

x=con.cursor()

x.execute("select * from candidates")

data=x.fetchall()

root=ET.Element("Candidates")

for i in data:
    candidate=ET.SubElement(root,"Candidate")
    ET.SubElement(candidate,"id").text=str(i[0])
    ET.SubElement(candidate,"name").text=i[1]
    ET.SubElement(candidate,"email").text=i[2]
    ET.SubElement(candidate,"phone").text=i[3]
    ET.SubElement(candidate,"skills").text=i[4]
    ET.SubElement(candidate,"education").text=i[5]

tree=ET.ElementTree(root)

export_path = os.path.join(BASE_DIR, "exports", "candidates.xml")

with open(export_path, "wb") as f:
    tree.write(f,encoding="utf-8",xml_declaration=True)

print("candidates data exported to candidates.xml successfully")

con.close()