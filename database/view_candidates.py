import sqlite3
con=sqlite3.connect('database/resumetracker.db')
x=con.cursor()
x.execute("select * from candidates")
data=x.fetchall()
for i in data:
    print(i)
con.close()
