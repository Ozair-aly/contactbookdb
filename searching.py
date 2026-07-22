from database import cursor
def search_contact():
    search_name = input("Enter your name: ")
    cursor.execute("select * from contacts where name = %s",
                   (search_name,))
    contacts = cursor.fetchall()
    if not contacts:
        print("contact not found")
    else:
        for contact in contacts:
            print(f"ID: {contact[0]}| Name: {contact[1]}| phone: {contact[2]}| Email: {contact[3]}") 
