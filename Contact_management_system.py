contacts={}
try:
    file=open("contacts.txt","r")
    for line in file:
        name,number=line.strip().split(":")
        contacts[name]=number
    file.close()
except FileExistsError:
    pass

def save_contacts():
    file=open("contacts.txt","w")
    for name,number in contacts.items():
        file.write(name + "," + number + "\n")
    file.close()

while True:
    print("\n----Contact Management----")
    print("1.Add Contact")
    print("2.View contacts")
    print("3.Search Contact")
    print("4.Update contact")
    print("5.Delete contact")
    print("6.Exit")
    choice=int(input("Enter your choice:"))

    if choice==1:
        name=input("Enter the name:")
        number=input("Enter contact number:")

        if name in contacts:
            print("Contact already exists.") 
        else:
            contacts[name]=number
            print("Contact added successfully.")
    
    elif choice == 2:
        if not contacts:
            print("No contacts available.")
        else:
            print("\n--- Contact List ---")
            for name, number in contacts.items():
                print(name, ":", number)

    elif choice == 3:
         name=input("Enter the name to search:")
         if name in contacts:
             print(f"{contacts[name]}")
         else:
             print("contacts does not exists")

    elif choice == 4:
        name=input("Enter the name to update:")
        if name in contacts:
            new_number=input("Enter new contact number:")
            contacts[name]=new_number
            print("Contact updated successfully.")
        else:
            print("Contact does not exist.")

    elif choice == 5:
        name=input("Enter the name to delete:")
        if name in contacts:
            contacts.pop(name)
            print("Contact deleted successfully.")
        else:
            print("Contact deosnt exists")

    elif choice == 6:
        print("Existing Contact Manager.")
        break
    else:
        print("invalid choice.Please try again")
