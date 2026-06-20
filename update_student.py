import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Kavya@123",
    database="studentdb"
)

cursor = conn.cursor()

sid = int(input("Enter Student ID: "))
new_cgpa = float(input("Enter New CGPA: "))

cursor.execute(
    "UPDATE students SET cgpa=%s WHERE id=%s",
    (new_cgpa, sid)
)

conn.commit()

if cursor.rowcount > 0:
    print("Student Updated Successfully")
else:
    print("Student Not Found")

conn.close()