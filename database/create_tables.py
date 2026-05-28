import sqlite3

con=sqlite3.connect('database/resumetracker.db')
x=con.cursor() #this is the cursor object which allows us to execute SQL commands
#candidates table
x.execute('''
          create table if not exists candidates(
              id integer primary key autoincrement,
              name text,
              email text,
              phone text,
              skills text,
              education text
          )''')

#application table
x.execute('''
          create table if not exists applications(
              app_id integer primary key autoincrement,
              company text,
              role text,
              status text,
              interview_date text
              
        ) ''')

con.commit()
con.close()