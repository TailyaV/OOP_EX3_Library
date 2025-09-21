import unittest
import os
import logging
import pandas as pd
from unittest.mock import patch, MagicMock
import tkinter as tk
import tkinter.messagebox as messagebox

from Librarian import Librarian
from Library import Library
from GUI import GUI
import hashlib

class MockTk(MagicMock):
    """Mock class for tkinter Tk to simulate GUI environment"""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.tk = MagicMock()


class TestGUI(unittest.TestCase):
    """Comprehensive tests for the GUI class"""

    def setUp(self):
        """Prepare test environment"""
        # Create test library instance
        self.library = Library()

        # Save original data from CSV files
        self.original_books_data = pd.read_csv('books.csv')
        self.original_users_data = pd.read_csv('users.csv')
        self.original_notify_data = pd.read_csv('notify.csv')

        # Configure logging
        logging.basicConfig(
            filename='library_status.log',
            level=logging.INFO,
            format='%(message)s'
        )

        # Save initial log content
        if os.path.exists('library_status.log'):
            with open('library_status.log', 'r') as f:
                self.original_log = f.read()
        else:
            self.original_log = ""

        # Patch various tkinter and messagebox methods
        self.tk_patcher = patch('tkinter.Tk', return_value=MockTk())
        self.frame_patcher = patch('tkinter.Frame')
        self.messagebox_patcher = patch('tkinter.messagebox.showwarning')

        self.mock_tk = self.tk_patcher.start()
        self.mock_frame = self.frame_patcher.start()
        self.mock_messagebox = self.messagebox_patcher.start()

    def tearDown(self):
        """Clean up after each test case"""
        # Stop patchers
        self.tk_patcher.stop()
        self.frame_patcher.stop()
        self.messagebox_patcher.stop()

        # Restore original CSV files
        self.original_books_data.to_csv('books.csv', index=False)
        self.original_users_data.to_csv('users.csv', index=False)
        self.original_notify_data.to_csv('notify.csv', index=False)

        # Restore original log
        with open('library_status.log', 'w') as f:
            f.write(self.original_log)

    def test_system_start(self):
        """Test login process"""
        gui = GUI(self.library)

        # Successful login
        Librarian("test_user1", "pass1")
        result = gui.system_start(self.mock_tk,self.mock_frame,"test_user1","pass1")

        self.assertTrue(result)

        # Failed login
        result = gui.system_start(self.mock_tk,self.mock_frame,"wrong_user","wrong_password" )

        self.assertFalse(result)

    def test_register(self):
        """Test librarian registration"""
        gui = GUI(self.library)

        result = gui.register(self.mock_tk,self.mock_frame,"new_librarian","new_password")

        self.assertTrue(result)

    def test_remove_book(self):
        """Test book removal"""
        gui = GUI(self.library)
        mock_frame = MagicMock()
        mock_root = MagicMock()

        # Use the 'Removable Book' from test data which is not loaned
        book_data = ['Removable Book', 'Remove Author', 'No', 1, 'Test Genre', 2022, 0, 0, "-"]

        # Attempt book removal
        gui.factory_selected_book(mock_frame, "Remove Book",book_data,mock_frame,mock_root)

        # Verify book was actually removed
        books_df = pd.read_csv('books.csv')
        book_exists = books_df[(books_df['title'] == "Removable Book") & (books_df['author'] == "Remove Author")]

        self.assertTrue(book_exists.empty)

    def test_remove_book_when_loaned(self):
        """Test attempting to remove a loaned book"""
        gui = GUI(self.library)
        mock_frame = MagicMock()
        mock_root = MagicMock()

        # Use the 'Test Book 2' which is loaned
        book_data = ['Catch-22','Joseph Heller','Yes',4,'Satire',1961,4,5,"-"]

        # Attempt book removal
        gui.factory_selected_book(mock_frame,"Remove Book",book_data,mock_frame,mock_root)

        # Verify book still exists
        books_df = pd.read_csv('books.csv')
        book_exists = books_df[(books_df['title'] == "Catch-22") & (books_df['author'] == "Joseph Heller")]

        self.assertFalse(book_exists.empty)

    def test_return_book(self):
        """Test book return"""
        gui = GUI(self.library)
        mock_frame = MagicMock()
        mock_root = MagicMock()

        # Use the 'Test Book 2' which is loaned
        book_data = ['Catch-22','Joseph Heller','Yes',4,'Satire',1961,4,5,"-"]

        # Attempt book return
        gui.factory_selected_book(mock_frame,"Return Book",book_data,mock_frame,mock_root)

        # Verify book return details
        books_df = pd.read_csv('books.csv')
        returned_book = books_df[(books_df['title'] == "Catch-22")]

        # Verify specific return conditions
        self.assertFalse(returned_book.empty)
        self.assertEqual(returned_book.iloc[0]['num_of_loaned'], 3)
        self.assertEqual(returned_book.iloc[0]['is_loaned'], 'No')

    def test_delete_noti(self):
        """Test notification deletion"""
        gui = GUI(self.library)
        mock_frame = MagicMock()
        mock_root = MagicMock()
        mock_select_w = MagicMock()

        # Use the test notification data
        noti_data = ['notify_user', '1234567890', 'Test Book', 'Test Message']

        # Attempt notification deletion
        gui.delete_noti(mock_frame,noti_data,mock_select_w,mock_root)

        # Verify notification was deleted
        notify_df = pd.read_csv('notify.csv')
        notification_exists = notify_df[(notify_df['name'] == "notify_user") &(notify_df['book'] == "Test Book")]

        self.assertTrue(notification_exists.empty)

    def test_add_to_waiting_list(self):
        """Test adding user to waiting list"""
        gui = GUI(self.library)
        mock_root = MagicMock()

        # Use the 'Test Book 2' which is loaned
        book_data = ['Catch-22','Joseph Heller','Yes',4,'Satire',1961,4,5,"-"]

        gui.user_waiting_list("waiting_user","1234567890",book_data,mock_root)

        # Verify user was added to waiting list
        books_df = pd.read_csv('books.csv')
        book_with_waiting_list = books_df[(books_df['title'] == "Catch-22") &(books_df['waiting_list'].str.contains("waiting_user"))]

        self.assertFalse(book_with_waiting_list.empty)


if __name__ == '__main__':
    unittest.main()