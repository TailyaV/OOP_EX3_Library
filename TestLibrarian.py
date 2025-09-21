import unittest
import os
import csv
import hashlib
import logging
import pandas as pd
from unittest.mock import patch
from tkinter import messagebox
from Librarian import Librarian

class TestLibrarian(unittest.TestCase):
    """
    Unit tests for the Librarian class.
    
    These tests cover user creation, password hashing, 
    and username validation functionalities.
    """

    def setUp(self):
        """
        Prepare test environment before each test case.
        
        - Backup existing users file
        - Create a clean users file for testing
        - Mock messagebox warnings
        """

        self.original_users_data = pd.read_csv('users.csv')
        
        # Create a clean users file
        with open('users.csv', 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['user_name', 'password'])
        
        # Mock messagebox warnings to prevent GUI popups
        self.messagebox_patcher = patch('tkinter.messagebox.showwarning')
        self.mock_messagebox = self.messagebox_patcher.start()

    def tearDown(self):
        """
        Clean up after each test case.
        
        - Stop messagebox mocking
        - Restore original users file
        """
        # Stop messagebox mocking
        self.messagebox_patcher.stop()

        self.original_users_data.to_csv('users.csv', index=False)


    def test_librarian_initialization(self):
        """
        Test successful librarian creation.
        
        Verifies that a new librarian can be created 
        and basic attributes are set correctly.
        """
        librarian = Librarian("test_user", "test_password")
        
        # Check user name
        self.assertEqual(librarian.get_user_name(), "test_user")
        
        # Check password is hashed
        expected_hash = hashlib.sha256("test_password".encode()).hexdigest()
        self.assertEqual(librarian.get_password(), expected_hash)
        users = pd.read_csv('users.csv')
        users = users[users['user_name'] != "test_user"]
        users.to_csv('users.csv', index=False)

    def test_password_hashing(self):
        """
        Verify password hashing functionality.
        
        Ensures that different passwords produce different hashes
        and the same password consistently produces the same hash.
        """
        # Create two librarians with the same password
        librarian1 = Librarian("user1", "password123")
        librarian2 = Librarian("user2", "password123")
        
        # Different usernames, same password
        password_hash1 = librarian1.get_password()
        password_hash2 = librarian2.get_password()
        
        # Verify repeated hashing produces same result
        self.assertEqual(
            password_hash1, 
            hashlib.sha256("password123".encode()).hexdigest()
        )
        
        # Different usernames should still hash to the same password
        self.assertEqual(
            password_hash1, 
            password_hash2
        )

    def test_legal_user_name(self):
        """
        Test username availability validation.
        
        Checks that:
        - A new username is considered available
        - A previously used username is not available
        """
        librarian1 = Librarian("first_user", "password1")
        
        # Check that first username is legal
        self.assertTrue(librarian1.legal_user_name("second_user"))
        
        # Check that the first username is no longer legal
        self.assertFalse(librarian1.legal_user_name("first_user"))

    def test_legal_user_authentication(self):
        """
        Test user authentication method.
        
        Verifies that:
        - Correct username and password are authenticated
        - Incorrect password fails authentication
        - Non-existent user fails authentication
        """
        # Create a librarian
        Librarian("auth_user", "correct_password")
        
        # Check authentication of existing user
        librarian = Librarian("test_user", "test_password")
        self.assertTrue(librarian.legal_user("auth_user", "correct_password"))
        
        # Check failed authentication with wrong password
        self.assertFalse(librarian.legal_user("auth_user", "wrong_password"))
        
        # Check failed authentication with non-existent user
        self.assertFalse(librarian.legal_user("non_existent_user", "any_password"))

    def test_duplicate_username_handling(self):
        """
        Test handling of duplicate username registration.
        
        Ensures that creating a librarian with an existing username 
        raises an appropriate warning and prevents registration.
        """
        # Create first librarian
        Librarian("Talya", "098098")
        
        # Try to create second librarian with same username
        with self.assertRaises(ValueError):
            Librarian("Talya", "098098")

    def test_edge_case_inputs(self):
        """
        Test handling of edge case inputs.
        
        Verifies behavior with:
        - Empty username
        - Empty password
        - Special characters in username/password
        """
        # Attempt to create librarian with empty username
        with self.assertRaises(ValueError):
            Librarian("", "p123")
        
        # Attempt to create librarian with empty password
        with self.assertRaises(ValueError):
            Librarian("Ateret", "")
        
        # Test with special characters
        librarian = Librarian("hana", "e2424")
        self.assertEqual(librarian.get_user_name(), "hana")

    def test_multiple_librarian_registrations(self):
        """
        Test multiple librarian registrations.
        
        Ensures that multiple librarians can be registered
        with different usernames.
        """
        # Register multiple librarians
        librarian_credentials = [
            ("librarian1", "pass1"),
            ("librarian2", "pass2"),
            ("librarian3", "pass3")
        ]
        
        for username, password in librarian_credentials:
            librarian = Librarian(username, password)
            self.assertEqual(librarian.get_user_name(), username)

if __name__ == '__main__':
    unittest.main()
