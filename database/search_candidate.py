import sqlite3
con=sqlite3.connect('database/resumetracker.db')
x=con.cursor()
skill=input("Enter the skill to search:")

x.execute("select * from candidates where skills like ?",('%'+skill+'%',))

data=x.fetchall()
if data:
    print("\n Candidates found: \n")
    for i in data:
        print(i)
else:
    print("No Candidate found")

con.close()
