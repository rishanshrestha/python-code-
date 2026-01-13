 # 1. Filter alphabetic strings only
# items = ['sql', '123', 'python', '456', 'data', '789']
# filtered_items = list(filter(lambda x: x.isalpha(), items))
# print(filtered_items)

# Output: ['sql', 'python', 'data']

# 2. Filter products that are in stock
# products = [
#  {'id': 1, 'name': 'laptop', 'category': 'electronics', 'price': 1200, 'instock': True},
#  {'id': 2, 'name': 'smartphone', 'category': 'electronics', 'price': 800, 'instock': False},
#  {'id': 3, 'name': 'headphones', 'category': 'electronics', 'price': 150, 'instock': True},
#  {'id': 4, 'name': 'monitor', 'category': 'electronics', 'price': 300, 'instock': False}
# ]
# in_stock_products = list(filter(lambda x: x['instock'], products))
# print(in_stock_products)
# Output: [{'id': 1, 'name': 'laptop', 'category': 'electronics', 'price': 1200, 'instock': True}, {'id': 3, 'name': 'headphones', 'category': 'electronics', 'price': 150, 'instock': True}]


# 3.  Write a python function that calculates the sum of all numbers in a given range.
# def calculate_sum(start, end):
#     total = 0
#     for num in range(start, end + 1):
#         total += num
#     return total
# print(calculate_sum(1, 10))  # Output: 55
# print(calculate_sum(5, 15))  # Output: 110


# 4.Create a simple calculator program using Python functions.
# def add(a, b):
#     return a + b
# def subtract(a, b):
#     return a - b
# def multiply(a, b):
#     return a * b
# def divide(a, b):
#     if b == 0:
#         return "Error: Division by zero is not allowed."
#     return a / b
# def calculator():
#     while True:
#         print("Select operation:")
#         print("1. Add")
#         print("2. Subtract")
#         print("3. Multiply")
#         print("4. Divide")
#         print("5. Exit")
#         choice = input("Enter choice (1/2/3/4/5): ")
#         if choice == '5':
#             print("Exiting the calculator. Goodbye!")
#             break
#         if choice in ['1', '2', '3', '4']:
#             num1 = float(input("Enter first number: "))
#             num2 = float(input("Enter second number: "))
#             if choice == '1':
#                 print(f"{num1} + {num2} = {add(num1, num2)}")
#             elif choice == '2':
#                 print(f"{num1} - {num2} = {subtract(num1, num2)}")
#             elif choice == '3':
#                 print(f"{num1} * {num2} = {multiply(num1, num2)}")
#             elif choice == '4':
#                 print(f"{num1} / {num2} = {divide(num1, num2)}")
#         else:
#             print("Invalid input. Please select a valid operation.")
# calculator()


# 5. Given a list of course dictionaries, write a Python program using a lambda function
# to filter and display only those courses that belong to the 'history' genre.

# course = [ {'title': 'Ancient Civilizations', 'genre': 'history'}, {'title': 'Corporate Finance', 'genre': 'commerce'}, {'title': 'Modern World History', 'genre': 'history'}]

# history_courses = list(filter(lambda x: x['genre'] == 'history', course))
# print(history_courses)
#Output: [{'title': 'Ancient Civilizations', 'genre': 'history'}, {'title': 'Modern World History', 'genre': 'history'}]


# 6. You have a list of blacklisted domains. Write a Python program using a lambda
# function to filter a list of emails and return only the ones that are considered spam

# emails = [
#     'ram.sharma@gmail.com',
#     'spam@hooya.com',
#     'virus@malware.net',
#     'shyam.kumar@workcorp.com'
# ]

# blacklist = ('@hooya.com', '@malware.net')

# spam_emails = list(
#     filter(lambda email: email.endswith(blacklist), emails)
# )

# print(spam_emails)


# 7. Applying a 20% discount to all items in a shopping cart:
# price = [100, 50, 200, 75] implement using lambda function

# prices = [100, 50, 200, 75]
# discounted_prices = list(map(lambda x: x * 0.8, prices))
# print(discounted_prices)
#Output: [80.0, 40.0, 160.0, 60.0]


# 8 .Create a function, skip_two that takes a list as input, and returns a list that: Starts
# with the second element of the input. While skipping every two elements. Does
# not keep any element whose index is greater than 11

# def skip_two(input_list):
#     return [input_list[i] for i in range(1, min(len(input_list), 12), 3)]
# print(skip_two([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]))

# Output: [1, 4, 7, 10]


# 9.  Create a function, remove_at_idx, with the following features:
#  Takes a list as its first argument.
#  Takes a positive index as its second argument.
#  Removes the element at the given index and decreases the index of all
# subsequent elements by one.
#  Returns a new list

# def remove_at_idx(input_list, index):
#     if index < 0 or index >= len(input_list):
#         return input_list
#     return input_list[:index] + input_list[index + 1:]
# print(remove_at_idx([10, 20, 30, 40, 50], 2))  # Output: [10, 20, 40, 50]
# print(remove_at_idx([1, 2, 3, 4, 5], 0))    # Output: [2, 3, 4, 5]


# 10. You are developing a data-cleaning tool for a messaging application. The
# application collects user input which may contain special characters like @, #, !,
# %, etc., which could be problematic during processing or searching. To sanitize
# this input, your task is to replace all special characters with a # symbol, while
# keeping letters and digits unchanged. Write a Python program that:
#  Accepts a string input from the user.
#  Replaces all non-alphanumeric characters (special characters) with #.
#  Prints the cleaned string.

# def sanitize_input(user_input):
#     return ''.join(char if char.isalnum() else '#' for char in user_input)
# user_input = input("Enter a string: ")
# cleaned_string = sanitize_input(user_input)
# print("Cleaned string:", cleaned_string)

# Example usage:
# Input: Hello, World! Welcome to Python 3.8.
# Output: Hello##World#Welcome to Python 3#8#


# 11. . Write a Python program that implements a simple user registration and login
# system with the following requirements:
# Create a global dictionary called users_db to store user information. Implement a
# register_user(username, password, email) function that:
#  Checks if the username already exists and returns ‘Username
# already exists’ if it does
#  Stores the user's password and email in the database
#  Returns a success message in the format: Registration successful for
# {username}
# Implement a login_user(username, password) function that:
#  Returns ‘User not found’ if the username doesn't exist
#  Returns ‘Incorrect password’ if the password is wrong
#  Returns ‘Welcome back, {username}’ if login is successful
#  Test the program by registering three users:
#  ram with password ‘ram123’ and email ‘ram@email.com’
#  shyam with password ‘shyam456’ and email ‘shyam@email.com’
#  hari with password ‘hari231’ and email ‘hari@email.co

# users_db = {}

# def register_user(username, password, email):
#     if username in users_db:
#         return 'Username already exists'
#     users_db[username] = {'password': password, 'email': email}
#     return f'Registration successful for {username}'

# def login_user(username, password):
#     if username not in users_db:
#         return 'User not found'
#     if users_db[username]['password'] != password:
#         return 'Incorrect password'
#     return f'Welcome back, {username}'

# # Register users
# print(register_user('ram', 'ram123', 'ram@gmail.com'))
# print(register_user('shyam', 'shyam123', 'shyam@gmail.com'))

# # Attempt duplicate registration
# print(register_user('ram', 'newpass', 'ram2@gmail.com'))

# # Login attempts
# print(login_user('ram', 'ram123'))     # correct
# print(login_user('ram', 'wrongpass'))  # wrong password
# print(login_user('hari', 'hari123'))   # user not found


# 12.  Develop a Python program for managing product inventory using a dictionary
# stored in a list.
# 1. Initialize inventory as a list of dictionaries: [{'name': 'Laptop', 'price': 50000,
# 'quantity': 5}]
# 2. Menu options:
#  Add new product (name, price, quantity)
#  View all products in a formatted table
#  Update product details (by product name)
#  Delete a product
#  Calculate total inventory value
#  Exit
#  3. Ensure price and quantity are positive numbers
#  4. Prevent duplicate product names
#  5. Show confirmation messages for all operations

# inventory = [{'name': 'Laptop', 'price': 50000, 'quantity': 5}]
# def add_product(name, price, quantity):
#     for product in inventory:
#         if product['name'].lower() == name.lower():
#             return "Product already exists."
#     if price <= 0 or quantity <= 0:
#         return "Price and quantity must be positive numbers."
#     inventory.append({'name': name, 'price': price, 'quantity': quantity})
#     return f"Product {name} added successfully."
# def view_products():
#     print(f"{'Name':<15}{'Price':<10}{'Quantity':<10}")
#     print("-" * 35)
#     for product in inventory:
#         print(f"{product['name']:<15}{product['price']:<10}{product['quantity']:<10}")
# def update_product(name, price=None, quantity=None):
#     for product in inventory:
#         if product['name'].lower() == name.lower():
#             if price is not None:
#                 if price <= 0:
#                     return "Price must be a positive number."
#                 product['price'] = price
#             if quantity is not None:
#                 if quantity <= 0:
#                     return "Quantity must be a positive number."
#                 product['quantity'] = quantity
#             return f"Product {name} updated successfully."
#     return "Product not found."
# def delete_product(name):
#     for i, product in enumerate(inventory):
#         if product['name'].lower() == name.lower():
#             del inventory[i]
#             return f"Product {name} deleted successfully."
#     return "Product not found."
# def calculate_total_value():
#     total_value = sum(product['price'] * product['quantity'] for product in inventory)
#     return f"Total inventory value: {total_value}"
# def inventory_menu():
#     while True:
#         print("\nInventory Management Menu:")
#         print("1. Add New Product")
#         print("2. View All Products")
#         print("3. Update Product Details")
#         print("4. Delete a Product")
#         print("5. Calculate Total Inventory Value")
#         print("6. Exit")
#         choice = input("Enter your choice (1-6): ")
#         if choice == '1':
#             name = input("Enter product name: ")
#             price = float(input("Enter product price: "))
#             quantity = int(input("Enter product quantity: "))
#             print(add_product(name, price, quantity))
#         elif choice == '2':
#             view_products()
#         elif choice == '3':
#             name = input("Enter product name to update: ")
#             price_input = input("Enter new price (leave blank to skip): ")
#             quantity_input = input("Enter new quantity (leave blank to skip): ")
#             price = float(price_input) if price_input else None
#             quantity = int(quantity_input) if quantity_input else None
#             print(update_product(name, price, quantity))
#         elif choice == '4':
#             name = input("Enter product name to delete: ")
#             print(delete_product(name))
#         elif choice == '5':
#             print(calculate_total_value())
#         elif choice == '6':
#             print("Exiting inventory management. Goodbye!")
#             break
#         else:
#             print("Invalid choice. Please try again.")
# Uncomment the line below to run the inventory menu
# inventory_menu()


# 13. Build a contact management system using nested data structures.
# Initialize contacts as: [{'name': ’Ram kc’, 'phone': '9801234567', 'email':
# 'ram@email.com'}]
# 2. Menu features:
#  Add contact (name, phone, email)
#  Display all contacts
#  Search contact by name
#  Update contact information
#  Delete contact
#  Sort contacts alphabetically
#  Exit
# 3. Validate phone number format (10 digits)
# 4. Validate email format (contains @ and.)
# 5. Prevent duplicate contacts
# Bidhata=Priyanka
# Rani = sambriddhi
# Arbin = nischay
# contacts = [{'name': 'Ram kc', 'phone': '9801234567', 'email': 'ram@email.com'}]

# def add_contact(name, phone, email):
#     if not phone.isdigit() or len(phone) != 10:
#         return "Invalid phone number. Please enter a 10-digit number."
#     if '@' not in email or '.' not in email:
#         return "Invalid email format."
#     for contact in contacts:
#         if contact['name'].lower() == name.lower():
#             return "Contact already exists."
#     contacts.append({'name': name, 'phone': phone, 'email': email})
#     return f"Contact {name} added successfully."

# def display_contacts():
#     print(f"{'Name':<20}{'Phone':<15}{'Email':<30}")
#     print("-" * 65)
#     for contact in contacts:
#         print(f"{contact['name']:<20}{contact['phone']:<15}{contact['email']:<30}")

# def search_contact(name):
#     for contact in contacts:
#         if contact['name'].lower() == name.lower():
#             print(f"Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")
#             return
#     print("Contact not found.")

# def update_contact(name, phone=None, email=None):
#     for i, contact in enumerate(contacts):
#         if contact['name'].lower() == name.lower():
#             if phone is not None and (not phone.isdigit() or len(phone) != 10):
#                 return "Invalid phone number. Please enter a 10-digit number."
#             if email is not None and ('@' not in email or '.' not in email):
#                 return "Invalid email format."
#             contacts[i] = {'name': name, 'phone': phone or contact['phone'], 'email': email or contact['email']}
#             return f"Contact {name} updated successfully."
#     return "Contact not found."

# def delete_contact(name):
#     for i, contact in enumerate(contacts):
#         if contact['name'].lower() == name.lower():
#             del contacts[i]
#             return f"Contact {name} deleted successfully."
#     return "Contact not found."

# def sort_contacts():
#     contacts.sort(key=lambda x: x['name'])

# def contact_menu():
#     while True:
#         print("\nContact Management Menu:")
#         print("1. Add Contact")
#         print("2. Display All Contacts")
#         print("3. Search Contact")
#         print("4. Update Contact")
#         print("5. Delete Contact")
#         print("6. Sort Contacts Alphabetically")
#         print("7. Exit")
#         choice = input("Enter your choice (1-7): ")
#         if choice == '1':
#             name = input("Enter name: ")
#             phone = input("Enter phone number (10 digits): ")
#             email = input("Enter email address: ")
#             print(add_contact(name, phone, email))
#         elif choice == '2':
#             display_contacts()
#         elif choice == '3':
#             name = input("Enter name to search: ")
#             search_contact(name)
#         elif choice == '4':
#             name = input("Enter name to update: ")
#             phone_input = input("Enter new phone number (leave blank to skip): ")
#             email_input = input("Enter new email address (leave blank to skip): ")
#             phone = phone_input if phone_input else None
#             email = email_input if email_input else None
#             print(update_contact(name, phone=phone, email=email))
#         elif choice == '5':
#             name = input("Enter name to delete: ")
#             print(delete_contact(name))
#         elif choice == '6':
#             sort_contacts()
#             display_contacts()
#         elif choice == '7':
#             break
#         else:
#             print("Invalid choice. Please try again.")
# Uncomment the line below to run the contact menu
# contact_menu()




