import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="stay_tuned12",
    database="contact_book"
)

cursor = db.cursor()

print("Connected to MySQL Successfully!")

