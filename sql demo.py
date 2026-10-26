import sqlite3

conn = sqlite3.connect(":memory:")
conn.executescript("""
CREATE TABLE courses (course_code INTEGER PRIMARY KEY, course_name TEXT);
CREATE TABLE students (student_id INTEGER PRIMARY KEY, name TEXT, course_code INTEGER);
INSERT INTO courses VALUES (123,'Math'),(124,'English'),(125,'Science');
INSERT INTO students VALUES (1,'Jahz',123),(2,'James',125),(3,'Jairus',123);
""")

query = """
SELECT c.course_code, student_id, s.name
FROM courses c
LEFT JOIN students s ON c.course_code = s.course_code;
"""

for row in conn.execute(query):
    print(row)