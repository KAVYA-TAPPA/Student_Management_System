import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Kavya@123",
    database="studentdb"
)

cursor = conn.cursor()

cursor.execute("SELECT * FROM students")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()