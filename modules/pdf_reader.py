from PyPDF2 import PdfReader
import re
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

resume_path = os.path.join(BASE_DIR, "resumes", "My new resume.pdf")

reader=PdfReader(resume_path)

text=""

for i in reader.pages:
    text+=i.extract_text()

print(text)
