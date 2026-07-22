from database import cursor,db
def update_contact():
    up_contact = input("Enter the contact ID: ")
    cursor.execute("select * from contacts where id = %s",
                   (up_contact,))
    contact = cursor.fetchone()
    if not contact:
        print("invalid ID")
        return
    
    print("\nCurrent details:")
    print(f"Name: {contact[1]}")
    print(f"Phone: {contact[2]}")
    print(f"email: {contact[3]}")
    
    new_name = input("Enter new name: ")
    new_phone = input("Enter new phone number: ")
    new_email = input("Enter new Email: ")

    cursor.execute("update contacts set name = %s,phone = %s,email = %s where id = %s",
                   (new_name, new_phone, new_email,up_contact))
    db.commit()
    print("Contact Updated Successful")
