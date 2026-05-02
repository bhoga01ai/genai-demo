import sqlite3

conn=sqlite3.connect("STUDENT.db")

cursor=conn.execute('''
CREATE TABLE IF NOT EXISTS student (name VARCHAR(25), class VARCHAR(25), section VARCHAR(25), marks int)
'''
)

## insert rows

row1='''
INSERT INTO student VALUES("Venkat","Data Science","1", 95)
'''
row2='''
INSERT INTO student VALUES("Venu","Data Science","3", 93)
'''
row3='''
INSERT INTO student VALUES("Rashmi","GenAI","1", 87)
'''
row4='''
INSERT INTO student VALUES("priya","GenAI","1", 94)
'''
row5='''
INSERT INTO student VALUES("prasad","GenAI","1", 90)
'''
cursor.execute(row1)
cursor.execute(row2)
cursor.execute(row3)
cursor.execute(row4)

data = cursor.execute('''
SELECT * FROM student
'''
)

for row in data:
    print(row)

conn.commit()
conn.close()