print("Program Started")
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Kavya@123",
    database="studentdb"
)

cursor = conn.cursor()

sid = int(input("Enter Student ID to Delete: "))

cursor.execute("DELETE FROM students WHERE id=%s", (sid,))

conn.commit()

if cursor.rowcount > 0:
    print("Student Deleted Successfully")
else:
    print("Student Not Found")

conn.close()