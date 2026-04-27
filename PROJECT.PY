# Smart Personal Data Organizer (SPDO)

data = []

# Function to add data
def add_data():
    name = input("Enter Name: ")
    phone = input("Enter Phone: ")
    email = input("Enter Email: ")
    
    record = {
        "name": name,
        "phone": phone,
        "email": email
    }
    
    data.append(record)
    print("Data added successfully!\n")


# Function to display data
def display_data():
    if not data:
        print("No records found!\n")
        return
    
    for i, record in enumerate(data):
        print(f"\nRecord {i+1}")
        print("Name:", record["name"])
        print("Phone:", record["phone"])
        print("Email:", record["email"])
    print()


# Function to search data
def search_data():
    name = input("Enter name to search: ")
    
    found = False
    for record in data:
        if record["name"].lower() == name.lower():
            print("\nRecord Found!")
            print(record)
            found = True
            break
    
    if not found:
        print("Record not found!\n")


# Function to delete data
def delete_data():
    name = input("Enter name to delete: ")
    
    for record in data:
        if record["name"].lower() == name.lower():
            data.remove(record)
            print("Record deleted successfully!\n")
            return
    
    print("Record not found!\n")


# Main Menu
while True:
    print("===== Smart Personal Data Organizer =====")
    print("1. Add Data")
    print("2. Display Data")
    print("3. Search Data")
    print("4. Delete Data")
    print("5. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == '1':
        add_data()
    elif choice == '2':
        display_data()
    elif choice == '3':
        search_data()
    elif choice == '4':
        delete_data()
    elif choice == '5':
        print("Exiting program...")
        break
    else:
        print("Invalid choice!\n")