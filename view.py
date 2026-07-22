from database import cursor

def view_contacts():
    cursor.execute("select * from contacts")
    contacts = cursor.fetchall()
    if not contacts:
        print("No contacts found")
    else:
        print("\n---CONTACT LIST---")
        for contact in contacts:
            print(f"ID: {contact[0]}| Name: {contact[1]}| phone: {contact[2]}| Email: {contact[3]}")
            print("-"*80)