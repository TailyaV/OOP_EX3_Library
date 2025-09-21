import shutil
import unittest
import logging
import pandas as pd
import os
from unittest.mock import patch, MagicMock
from Library import Library
from GUI import GUI
from Book import Book
from Notify import Notify

class MockTk(MagicMock):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.tk = MagicMock()

class TestForLogEdgeCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # יצירת גיבוי לקבצים המקוריים
        shutil.copy('books.csv', 'books_backup.csv')
        shutil.copy('users.csv', 'users_backup.csv')
        shutil.copy('notify.csv', 'notify_backup.csv')
        shutil.copy('library_status.log', 'log_backup.log') if os.path.exists('library_status.log') else None

        logging.basicConfig(
            filename='library_status.log',
            level=logging.INFO,
            format='%(message)s'
        )

        books_data = {
            'title': ['Empty Copies', 'Max Loans', 'Long Title' * 10],
            'author': ['No Author', 'Multiple Authors', 'Unknown'],
            'is_loaned': ['Yes', 'Yes', 'No'],
            'copies': [0, 999, 1],
            'genre': ['Fiction', 'Multiple', 'Unknown'],
            'year': [9999, 2000, 1800],
            'num_of_loaned': [0, 999, 0],
            'time_of_used': [0, 100, 0],
            'waiting_list': [
                'user1:123:N,user2:456:N',
                '-',
                'invalid_format'
            ]
        }
        pd.DataFrame(books_data).to_csv('books.csv', index=False)

    @classmethod
    def tearDownClass(cls):
        # החזרת הקבצים למצבם המקורי בסוף כל סדרת בדיקות
        shutil.copy('books_backup.csv', 'books.csv')
        shutil.copy('users_backup.csv', 'users.csv')
        shutil.copy('notify_backup.csv', 'notify.csv')

        # החזרת הלוג
        if os.path.exists('log_backup.log'):
            shutil.copy('log_backup.log', 'library_status.log')

        # ניקוי קבצי הגיבוי
        os.remove('books_backup.csv')
        os.remove('users_backup.csv')
        os.remove('notify_backup.csv')
        os.remove('log_backup.log') if os.path.exists('log_backup.log') else None

    def setUp(self):
        self.mock_tk = MockTk()
        self.mock_frame = MagicMock()
        self.mock_frame.tk = MagicMock()

        # Patches
        self.tk_patcher = patch('tkinter.Tk', return_value=self.mock_tk)
        self.frame_patcher = patch('tkinter.Frame', return_value=self.mock_frame)
        self.treeview_patcher = patch('tkinter.ttk.Treeview', return_value=MagicMock())
        self.message_patcher = patch('tkinter.messagebox.showwarning')

        self.tk_mock = self.tk_patcher.start()
        self.frame_mock = self.frame_patcher.start()
        self.treeview_mock = self.treeview_patcher.start()
        self.message_mock = self.message_patcher.start()

        self.library = Library()
        self.gui = GUI(self.library)

        # שמירת המצב ההתחלתי של הלוג
        if os.path.exists('library_status.log'):
            with open('library_status.log', 'r') as f:
                self.original_log = f.read()
        else:
            self.original_log = ""

    def tearDown(self):
        # עצירת הפאטצ'ים
        self.tk_patcher.stop()
        self.frame_patcher.stop()
        self.treeview_patcher.stop()
        self.message_patcher.stop()

    # שאר הקוד נשאר כפי שהוא...

    def verify_log_after_action(self, action_func, expected_message):
        with open('library_status.log', 'r') as f:
            before_log = f.read()
        result = action_func()
        with open('library_status.log', 'r') as f:
            after_log = f.read()
        new_log_entries = after_log[len(before_log):]
        self.assertIn(f"- {expected_message}", new_log_entries)
        return result

    def test_empty_fields_login(self):
        def login_empty():
            return self.gui.system_start(self.mock_tk, self.mock_frame, "", "")
        result = self.verify_log_after_action(login_empty, "logged in fail")
        self.assertFalse(result)

    def test_borrow_unavailable_book(self):
        book = Book("Empty Copies", "No Author", 0, "Fiction", 9999)
        book_data = pd.read_csv('books.csv').iloc[0].tolist()
        
        def borrow_unavailable():
            return book.borrow_book(book_data)
        result = self.verify_log_after_action(borrow_unavailable, "book borrowed fail")
        self.assertFalse(result)


    def test_return_unloaned_book(self):
        book = Book("Long Title", "Unknown", 1, "Unknown", 1800)
        book_data = pd.read_csv('books.csv').iloc[2].tolist()
        
        def return_unloaned():
            return book.return_book(book_data)
        result = self.verify_log_after_action(return_unloaned, "book returned fail")
        self.assertFalse(result)

    def test_view_non_existent_category(self):
        def view_invalid():
            return self.gui.factory_view_book("Other geners")
        result = self.verify_log_after_action(view_invalid, "Displayed book by category successfully")
        self.assertTrue(result)

    def test_max_loans_reached(self):
        book = Book("Max Loans", "Multiple Authors", 999, "Multiple", 2000)
        book_data = pd.read_csv('books.csv').iloc[1].tolist()
        
        def borrow_max():
            return book.borrow_book(book_data)
        result = self.verify_log_after_action(borrow_max, "book borrowed fail")
        self.assertFalse(result)

    def test_invalid_waiting_list(self):
        book = Book("Long Title", "Unknown", 1, "Unknown", 1800)
        book_data = pd.read_csv('books.csv').iloc[2].tolist()
        
        def handle_invalid_list():
            self.gui.user_waiting_list("test_user", "12345", book_data, self.mock_tk)
            books_df = pd.read_csv('books.csv')
            return "test_user:12345" in str(books_df.iloc[2]['waiting_list'])
        self.assertTrue(handle_invalid_list())

if __name__ == '__main__':
    unittest.main()
