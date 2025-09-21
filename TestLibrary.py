import unittest
import os
import logging
import pandas as pd
from unittest.mock import patch
from tkinter import messagebox
from Library import Library
import hashlib

class TestLibrary(unittest.TestCase):
    """
    Unit tests for the Library class.
    
    These tests cover various scenarios of library system management,
    including singleton pattern, user registration, and edge cases.
    """

    def setUp(self):
        """
        Prepare test environment before each test case.
        
        - Backup existing users file
        - Create a clean users file for testing
        - Configure logging
        - Mock messagebox warnings
        """
        self.original_users_data = pd.read_csv('users.csv')
        
        # Create a clean users file with an initial user
        users_data = {
            'user_name': ['existing_user'],
            'password': [hashlib.sha256('existing_password'.encode()).hexdigest()]
        }
        pd.DataFrame(users_data).to_csv('users.csv', index=False)
        
        # Configure logging
        logging.basicConfig(
            filename='library_status.log', 
            level=logging.INFO, 
            format='%(message)s'
        )

        # Mock messagebox warnings to prevent GUI popups during testing
        self.messagebox_patcher = patch('tkinter.messagebox.showwarning')
        self.mock_messagebox = self.messagebox_patcher.start()

        # Save initial log content
        if os.path.exists('library_status.log'):
            with open('library_status.log', 'r') as f:
                self.original_log = f.read()
        else:
            self.original_log = ""

    def tearDown(self):
        """
        Clean up after each test case.
        
        - Stop messagebox mocking
        - Remove temporary users file
        - Restore original users file
        - Restore original log file
        """
        # Stop messagebox mocking
        self.messagebox_patcher.stop()

        self.original_users_data.to_csv('users.csv', index=False)

        # Restore original log file
        with open('library_status.log', 'w') as f:
            f.write(self.original_log)

    def test_singleton_implementation(self):
        """
        Verify that Library follows the Singleton design pattern.
        
        Ensures that multiple calls to Library() return the same instance.
        """
        library1 = Library()
        library2 = Library()
        
        self.assertIs(library1, library2, "Library should be a single instance")

    def test_register_librarian_success(self):
        """
        Test successful librarian registration.
        
        Verifies that a new librarian can be added to the system 
        and appears in the librarians dictionary.
        """
        library = Library()
        
        # Register a new librarian
        library.register_librarian("new_librarian", "new_password")
        
        # Check that the librarian is in the dictionary
        librarians = library.get_librarian()
        self.assertIn("new_librarian", librarians)

    def test_register_duplicate_librarian(self):
        """
        Test registration of a librarian with an existing username.
        
        Ensures that registering a librarian with an already used username 
        raises a ValueError.
        """
        library = Library()
        
        # Register first librarian
        library.register_librarian("test_user", "password1")
        
        # Attempt to register another librarian with the same username
        with self.assertRaises(ValueError):
            library.register_librarian("test_user", "password2")

    def test_get_librarian_returns_correct_dictionary(self):
        """
        Verify that the librarian dictionary works correctly.
        
        Checks that multiple librarians can be added and retrieved.
        """
        library = Library()
        
        # Register multiple librarians
        library.register_librarian("Noam", "pass1")
        library.register_librarian("Moshe", "pass2")
        
        librarians = library.get_librarian()
        
        # Verify both librarians are in the dictionary
        self.assertIn("Noam", librarians)
        self.assertIn("Moshe", librarians)

    def test_register_librarian_with_invalid_input(self):
        """
        Test registration with invalid input.
        
        Ensures that empty usernames or passwords are not allowed.
        """
        library = Library()
        
        # Try to register with empty username
        with self.assertRaises(ValueError):
            library.register_librarian("", "8989")
        
        # Try to register with empty password
        with self.assertRaises(ValueError):
            library.register_librarian("Ateret", "")

    def test_multiple_librarian_registrations(self):
        """
        Verify multiple librarian registrations.
        
        Checks that multiple librarians can be added to the system.
        """
        library = Library()
        
        # Register multiple librarians
        library.register_librarian("librarian1", "pass1")
        library.register_librarian("librarian2", "pass2")
        library.register_librarian("librarian3", "pass3")
        
        # Verify librarians are added
        librarians = library.get_librarian()
        self.assertGreaterEqual(len(librarians), 3)
        self.assertIn("librarian1", librarians)
        self.assertIn("librarian2", librarians)
        self.assertIn("librarian3", librarians)

if __name__ == '__main__':
    unittest.main()
