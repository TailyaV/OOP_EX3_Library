from Librarian import *

# Singleton class representing a Library system.
class Library:
    __instance = None
    __librarian = {}

    # Singleton implementation: ensures only one instance of Library is created.
    def __new__(cls):
        if cls.__instance is None:
            cls.__instance = super(Library, cls).__new__(cls)
        return cls.__instance

    # Add a librarian's credentials to the library system.
    def librarian_lib(self, librarian):
        self.__librarian[librarian.get_user_name()] = librarian.get_password() # Store the librarian's username and hashed password in the dictionary.

    # Retrieve the dictionary of registered librarians.
    def get_librarian(self):
        return self.__librarian

    # Register a new librarian in the library system.
    def register_librarian(self, lib_name:str, password:str):
        try:
            # if lib_name == "" or password == "":
            #     raise ValueError
            Librarian(lib_name, password) # Create a new Librarian object (validates the username and hashes the password).
            self.__librarian[lib_name] = password # Add the librarian's username and plaintext password to the dictionary.
        except:
            raise ValueError




