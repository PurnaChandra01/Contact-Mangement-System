import json
import os

FILE_NAME = "contacts.json"

# Loading contacts from JSON file
def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Saving contacts in JSON file
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

# Contact class
class Contact:
    def __init__(self, contact_id, name, phone, email, address):
        self.contact_id = contact_id
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address

    def to_dict(self):
        return {
            "id": self.contact_id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "address": self.address
        }

# Adding new contact
def add_contact(contacts):
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()
    address = input("Enter address: ").strip()

    if not name or not phone:
        print("Name and phone number are required.")
        return

    if not phone.isdigit() or len(phone) != 10:
        print("Enter a valid 10-digit phone number.")
        return

    for contact in contacts:
        if contact["phone"] == phone:
            print("This phone number already exists.")
            return

    contact_id = max(
        (contact["id"] for contact in contacts),
        default=0
    ) + 1

    new_contact = Contact(
        contact_id, name, phone, email, address
    )

    contacts.append(new_contact.to_dict())
    save_contacts(contacts)

    print("Contact added successfully!")

# Viewing all contacts
def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return

    print("\n----- ALL CONTACTS -----")

    for contact in contacts:
        print("\nID:", contact["id"])
        print("Name:", contact["name"])
        print("Phone:", contact["phone"])
        print("Email:", contact["email"])
        print("Address:", contact["address"])

# Searching for a contact
def search_contact(contacts):
    search_name = input("Enter name to search: ").strip().lower()

    found = False

    for contact in contacts:
        if search_name in contact["name"].lower():
            print(contact)
            found = True

    if not found:
        print("Contact not found.")

# Updating contact
def update_contact(contacts):
    try:
        contact_id = int(input("Enter contact ID to update: "))
    except ValueError:
        print("Enter a valid ID.")
        return

    for contact in contacts:
        if contact["id"] == contact_id:

            new_name = input("Enter new name: ").strip()
            new_phone = input("Enter new phone: ").strip()
            new_email = input("Enter new email: ").strip()
            new_address = input("Enter new address: ").strip()

            if not new_name or not new_phone:
                print("Name and phone are required.")
                return

            if not new_phone.isdigit() or len(new_phone) != 10:
                print("Enter a valid 10-digit phone number.")
                return

            for other in contacts:
                if other["id"] != contact_id and other["phone"] == new_phone:
                    print("This phone number belongs to another contact.")
                    return

            contact["name"] = new_name
            contact["phone"] = new_phone
            contact["email"] = new_email
            contact["address"] = new_address

            save_contacts(contacts)
            print("Contact updated successfully!")
            return

    print("Contact ID not found.")

# Deleting contact
def delete_contact(contacts):
    try:
        contact_id = int(input("Enter contact ID to delete: "))
    except ValueError:
        print("Enter a valid ID.")
        return

    for contact in contacts:
        if contact["id"] == contact_id:
            contacts.remove(contact)
            save_contacts(contacts)
            print("Contact deleted successfully!")
            return

    print("Contact ID not found.")

# Main menu
def main():
    contacts = load_contacts()

    while True:
        print("\n===== CONTACT MANAGEMENT SYSTEM =====")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            view_contacts(contacts)

        elif choice == "3":
            search_contact(contacts)

        elif choice == "4":
            update_contact(contacts)

        elif choice == "5":
            delete_contact(contacts)

        elif choice == "6":
            print("Thank you for using Contact Management System!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
