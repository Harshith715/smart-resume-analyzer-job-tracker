import sqlite3
con=sqlite3.connect('database/resumetracker.db')
x=con.cursor()
#inserting candidate data
x.execute('''
          insert into candidates(name,email,phone,skills,education) values(?,?,?,?,?)''',("Harshit","harshit@gmail.com","7995122263","Python,SQL,Data Analysis","B.Tech in Computer Science"))
con.commit()
print("Candidate data inserted successfully")
con.close()
