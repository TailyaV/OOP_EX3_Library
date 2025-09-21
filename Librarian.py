import csv
import hashlib
from tkinter import messagebox

'''
Represents a librarian user with authentication and file management.
'''
class Librarian:

    #Constructor to initialize a new user
    def __init__(self, user_name, password):
        # Check if the username is available using `legal_user_name`.
        if user_name == "" or password == "":
            raise ValueError
        if self.legal_user_name(user_name):
            self.user_name = user_name
            self.password = self.hash_password(password) # Hash the password and store it.
            self.user_files() # Save the user details in a file.
        else: # If the username is already taken:
            messagebox.showwarning("Error", "Username is already taken") # Show a warning pop-up.
            raise ValueError

    # Hash the password securely using SHA-256.
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest() # Encode and hash the password, returning its hex string.

    # Write the user's details to the `users.csv` file.
    def user_files(self):
        user_file = open("users.csv", mode="a", newline='')
        writer = csv.writer(user_file)
        user_details = [self.user_name, self.password]
        writer.writerow(user_details)
        user_file.close()

    # Check if the username is already registered in the `users.csv` file.
    def legal_user_name(self, user_name):
        flag = True
        with open("users.csv", "r", newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if user_name == row['user_name']:
                    flag = False
        return flag

    # Check if the username and password combination is valid.
    def legal_user(self, user_name, password):
        h_password = hashlib.sha256(password.encode()).hexdigest()
        with open("users.csv", "r", newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row['user_name'] == user_name and row['password'] == h_password:
                    return True
        return False
    # Get the username of the current user.
    def get_user_name(self):
        return self.user_name

    # Get the hashed password of the current user.
    def get_password(self):
        return self.password



