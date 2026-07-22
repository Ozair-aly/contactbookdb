from database import cursor,db
def delete_contact():
    contact_id = int(input("Enter Contact ID to delete: "))

    
    cursor.execute("SELECT * FROM contacts WHERE id = %s", (contact_id,))
    contact = cursor.fetchone()

    if not contact:
        print("Contact not found.")
        return

    
    cursor.execute(
        "DELETE FROM contacts WHERE id = %s",
        (contact_id,)
    )

    db.commit()  

    print("Contact deleted successfully!")