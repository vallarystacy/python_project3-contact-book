contacts= ["maya", "asha"]
while True:
    print ("======CONTACT BOOK=====")
    print ("1. Add Contact")
    print ("2. View Contacts")
    print ("3. Search Contact")
    print ("4. Delete Contact")
    print ("5. Exit")

    choice= int (input("Choose an Option:"))
    if choice ==1:
        name = input("Enter Contact name:")
        contacts.append(name)
        print ("Contact Added Successfully!")
    elif choice ==2:
        if len (contacts) ==0:
            print ("No Contacts found")
        else:
            print("Your Contacts:")
        for contact in contacts:
            print (contact)
    elif choice ==3:
        name =input("Enter contact to search:")

        if name in contacts:
            print("Contact found")
        else:
            print("Contact not found")
    elif choice ==4:
        name= input("Enter contact to delete:")
        if name in contacts:
            contacts.remove(name)
            print("Contact deleted successfully")
        else:
            print("Contact not found")
    elif choice ==5:
        print("Goodby")
        break







