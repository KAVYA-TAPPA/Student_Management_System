import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Kavya@123",
    database="studentdb"
)

cursor = conn.cursor()

sid = int(input("Enter Student ID: "))

cursor.execute("SELECT * FROM students WHERE id=%s", (sid,))

row = cursor.fetchone()

if row:
    print("Student Found:")
    print(row)
else:
    print("Student Not Found")

conn.close()