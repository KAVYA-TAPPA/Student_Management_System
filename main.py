import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Kavya@123",
    database="studentdb"
)

cursor = conn.cursor()

sid = int(input("Enter Student ID: "))
name = input("Enter Student Name: ")
branch = input("Enter Branch: ")
cgpa = float(input("Enter CGPA: "))

sql = "INSERT INTO students VALUES (%s, %s, %s, %s)"
values = (sid, name, branch, cgpa)

cursor.execute(sql, values)
conn.commit()

print("Student Added Successfully")

conn.close()