from database import cursor, db

def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    query = """
    INSERT INTO contacts(name, phone, email)
    VALUES (%s, %s, %s)
    """
    values = (name, phone, email)

    cursor.execute(query, values)
    db.commit()

    print("Contact Added Successfully!")

