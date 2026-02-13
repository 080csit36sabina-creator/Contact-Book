# Contact Book using File Handling

while True:
    print("\n--- CONTACT BOOK ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone number: ")

        file = open("contacts.txt", "a")
        file.write(name + " - " + phone + "\n")
        file.close()

        print("Contact saved successfully!")

    elif choice == "2":
        print("\nSaved Contacts:")
        file = open("contacts.txt", "r")
        print(file.read())
        file.close()

    elif choice == "3":
        print("Thank you for using Contact Book.")
        break

    else:
        print("Invalid choice. Try again.")
