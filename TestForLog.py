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


class TestForLog(unittest.TestCase):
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

        cls.setup_csv_files()

    @classmethod
    def setup_csv_files(cls):
        # יצירת קבצים עם נתוני בדיקה
        books_data = {
            'title': ['Test Book 1', 'Test Book 2', 'Test Book 3'],
            'author': ['Author 1', 'Author 2', 'Author 3'],
            'is_loaned': ['No', 'Yes', 'No'],
            'copies': [2, 1, 3],
            'genre': ['Fiction', 'Non-Fiction', 'Fiction'],
            'year': [2020, 2021, 2019],
            'num_of_loaned': [0, 1, 1],
            'time_of_used': [0, 5, 3],
            'waiting_list': ['-', 'user1:1234:send', '-']
        }
        pd.DataFrame(books_data).to_csv('books.csv', index=False)

        users_data = {
            'user_name': ['test_user'],
            'password': ['test_pass']
        }
        pd.DataFrame(users_data).to_csv('users.csv', index=False)

        notify_data = {
            'name': [],
            'phone': [],
            'book': [],
            'massage': []
        }
        pd.DataFrame(notify_data).to_csv('notify.csv', index=False)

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
        self.setup_gui_mocks()

        logging.basicConfig(
            filename='library_status.log',
            level=logging.INFO,
            format='%(message)s'
        )

        self.library = Library()
        self.gui = GUI(self.library)

    def tearDown(self):
        # עצירת הפאטצ'ים
        self.tk_patcher.stop()
        self.frame_patcher.stop()
        self.treeview_patcher.stop()
        self.message_patcher.stop()


    def setup_gui_mocks(self):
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

    def save_initial_state(self):
        if os.path.exists('library_status.log'):
            with open('library_status.log', 'r') as f:
                self.original_log = f.read()
        else:
            self.original_log = ""

        self.initial_books = pd.read_csv('books.csv')
        self.initial_users = pd.read_csv('users.csv')
        self.initial_notify = pd.read_csv('notify.csv')


    def verify_log_after_action(self, action_func, expected_message):
        with open('library_status.log', 'r') as f:
            before_log = f.read()
        result = action_func()
        with open('library_status.log', 'r') as f:
            after_log = f.read()
        new_log_entries = after_log[len(before_log):]
        self.assertIn(f"- {expected_message}", new_log_entries)
        return result

    def test_register_and_login(self):
        def register_new():
            return self.gui.register(self.mock_tk, self.mock_frame, "new_user", "new_pass")
        result = self.verify_log_after_action(register_new, "registered successfully")
        self.assertTrue(result)

        def login():
            return self.gui.system_start(self.mock_tk, self.mock_frame, "new_user", "new_pass")
        result = self.verify_log_after_action(login, "logged in successfully")
        self.assertTrue(result)

    def test_book_view_operations(self):
        def view_all():
            return self.gui.factory_view_book("All Books")
        result = self.verify_log_after_action(view_all, "Displayed all books successfully")
        self.assertTrue(result)

        def view_available():
            return self.gui.factory_view_book("Available books")
        result = self.verify_log_after_action(view_available, "Displayed available books successfully")
        self.assertTrue(result)

        def view_by_category():
            return self.gui.factory_view_book("Fiction")
        result = self.verify_log_after_action(view_by_category, "Displayed book by category successfully")
        self.assertTrue(result)

    def test_book_search_operations(self):
        book = Book("Test Book 1", "Author 1", 2, "Fiction", 2020)

        def search_by_title():
            return book.search_book("title", "Test Book 1")

        result = self.verify_log_after_action(search_by_title, "Search book Test Book 1 by name completed successfully")
        print(f"Debug: Result from verify_log_after_action: {result}")
        self.assertIsInstance(result, pd.DataFrame)
        self.assertFalse(result.empty)
        self.assertTrue("Test Book 1" in result['title'].values)

        def search_by_author():
            return book.search_book("author", "Author 1")

        result = self.verify_log_after_action(search_by_author,"Search book Author 1 by author name completed successfully")
        print(f"Debug: Result from verify_log_after_action: {result}")
        self.assertIsInstance(result, pd.DataFrame)
        self.assertFalse(result.empty)
        self.assertTrue("Author 1" in result['author'].values)

    def test_book_loan_operations(self):
        book = Book("Test Book 1", "Author 1", 2, "Fiction", 2020)
        book_data = pd.read_csv('books.csv').iloc[0].tolist()

        def borrow_book():
            return book.borrow_book(book_data)
        result = self.verify_log_after_action(borrow_book, "book borrowed successfully")
        self.assertTrue(result)

        updated_data = pd.read_csv('books.csv').iloc[0].tolist()
        def return_book():
            return book.return_book(updated_data)
        result = self.verify_log_after_action(return_book, "book returned successfully")
        self.assertTrue(result)

    def test_notification_system(self):
        notify = Notify("Test User", "1234567890", "Test Book 1", "Book is ready")

        def verify_notification():
            notify_df = pd.read_csv('notify.csv')
            return not notify_df.empty and notify_df.iloc[0]['book'] == "Test Book 1"
        self.assertTrue(verify_notification())

    def test_waiting_list(self):
        book = Book("Test Book 1", "Author 1", 2, "Fiction", 2020)
        book_data = pd.read_csv('books.csv').iloc[0].tolist()

        def add_to_waiting_list():
            self.gui.user_waiting_list("Test User", "1234567890", book_data, self.mock_tk)
            books_df = pd.read_csv('books.csv')
            return "Test User:1234567890" in str(books_df.iloc[0]['waiting_list'])
        self.assertTrue(add_to_waiting_list())

    def test_popular_books(self):
        book = Book("Test Book 1", "Author 1", 2, "Fiction", 2020)

        def check_popular():
            return book.pop_search()

        pop_books = check_popular()
        self.assertIsNotNone(pop_books)
        self.assertGreaterEqual(len(pop_books), 0)

if __name__ == '__main__':
    unittest.main()
