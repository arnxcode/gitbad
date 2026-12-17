print("Contact Book Pro\n")
contacts = {}

while True:
    print("\n1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit\n")

    choice = input("Whats your freaking choice??? ")

    if choice == "1":
        name = input("Name: ")
        phone = input("Phone: ")
        contacts[name] = phone
        print("Contact added")

    elif choice == "2":
        if not contacts:
            print("Book is empty")
        for name, phone in contacts.items():
            print(name, ">>", phone)

    elif choice == "3":
        search = input("Search name: ")
        if search in contacts:
            print("Contact found")
            print(search, ">>", contacts[search])
        else:
            print("No contact found bro")

    elif choice == "4":
        del_name = input("Which one?? ")
        if del_name in contacts:
            del contacts[del_name]
            print("Deleted")
        else:
            print("Not found bro")

    elif choice == "5":
        print("You have", len(contacts), "contacts in your book.")
        break

    else:
        print("Choose again")

print("Thats my book bro")