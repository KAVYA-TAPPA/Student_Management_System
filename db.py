import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Kavya@123",
    database="studentdb"
)

print("Database Connected Successfully")