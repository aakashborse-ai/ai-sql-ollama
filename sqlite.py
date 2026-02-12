# import sqlite3

# ##connect to the database
# conn = sqlite3.connect('student.db')
# ##create a cursor
# c = conn.cursor()
# ##create a table
# c.execute('''CREATE TABLE IF NOT EXISTS students
#              (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)''')
# ##insert some data
# c.execute("INSERT INTO students (name, age) VALUES ('Alice', 21)")
# c.execute("INSERT INTO students (name, age) VALUES ('Bob', 22)")
# c.execute("INSERT INTO students (name, age) VALUES ('Charlie', 23)")    
# c.execute("INSERT INTO students (name, age) VALUES ('David', 24)")
# c.execute("INSERT INTO students (name, age) VALUES ('Eve', 25)")
# ##commit the changes
# conn.commit()
# ##query the data
# c.execute("SELECT * FROM students")
# rows = c.fetchall()
# for row in rows:
#     print(row)
# ##close the connectionconn.close()                              
# # conn.close()
import sqlite3

# ==========================
# Connect to Database
# ==========================
conn = sqlite3.connect('student.db')
c = conn.cursor()

# ==========================
# Create Table (With More Columns)
# ==========================
c.execute('''
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    email TEXT,
    department TEXT,
    grade REAL
)
''')

# ==========================
# Insert Multiple Records
# ==========================
students_data = [
    ("Alice", 21, "alice@gmail.com", "Computer Science", 8.5),
    ("Bob", 22, "bob@gmail.com", "Mechanical", 7.8),
    ("Charlie", 23, "charlie@gmail.com", "Electrical", 9.1),
    ("David", 24, "david@gmail.com", "Civil", 6.9),
    ("Eve", 25, "eve@gmail.com", "Computer Science", 8.9),
    ("Frank", 20, "frank@gmail.com", "Mechanical", 7.5),
    ("Grace", 22, "grace@gmail.com", "Electrical", 8.2),
    ("Henry", 21, "henry@gmail.com", "Civil", 7.0),
    ("Ivy", 23, "ivy@gmail.com", "Computer Science", 9.3),
    ("Jack", 24, "jack@gmail.com", "Mechanical", 6.8)
]

c.executemany(
    "INSERT INTO students (name, age, email, department, grade) VALUES (?, ?, ?, ?, ?)",
    students_data
)

# ==========================
# Commit Changes
# ==========================
conn.commit()

# ==========================
# Fetch and Display Data
# ==========================
c.execute("SELECT * FROM students")
rows = c.fetchall()

for row in rows:
    print(row)

# ==========================
# Close Connection
# ==========================
conn.close()
