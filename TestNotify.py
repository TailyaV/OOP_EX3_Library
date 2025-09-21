import unittest

import pandas as pd

from Book import Book
from Library import Library
from Notify import Notify


class MyTestCase(unittest.TestCase):
    def setUp(self):
        self.lib = Library()


    def test_write_noti(self):
        book_data_arr = ["write_noty", "author", 3, "genre", 2024]
        Book.add_book(self.lib, book_data_arr)
        new_massage = "Im hear in notification"
        Notify("Tali", 548, book_data_arr[0], new_massage)
        notify = pd.read_csv('notify.csv')
        massageArr = notify['massage'].tolist()
        self.assertIn(new_massage, massageArr)
        notify = pd.read_csv('notify.csv')
        notify = notify[notify['massage'] != "Im hear in notification"]
        notify.to_csv('notify.csv', index=False)
        book = pd.read_csv('books.csv')
        book = book[book['title'] != "write_noty"]
        book.to_csv('books.csv', index=False)


    def test_notify_done(self):
        book_data_arr = ["done_noty", "author", 3, "genre", 2024]
        Book.add_book(self.lib, book_data_arr)
        books = pd.read_csv('books.csv')
        books.loc[books['title'] == book_data_arr[0], 'waiting_list'] = 'Ateret:800:N'
        books.to_csv('books.csv', index=False)
        new_massage = "new notification"
        phone = 800
        Notify("Ateret", phone, book_data_arr[0], new_massage)
        notify = pd.read_csv('notify.csv')
        n_N = notify[notify['phone'] == phone]['name'].iloc[0]
        n_P = notify[notify['phone'] == phone]['phone'].iloc[0]
        n_B = notify[notify['phone'] == phone]['book'].iloc[0]
        n_M = notify[notify['phone'] == phone]['massage'].iloc[0]
        row_notify = [n_N, int(n_P), n_B, n_M]
        Notify.notify_done(self.lib, row_notify)
        notify2 = pd.read_csv('notify.csv')
        result = notify2['phone'].tolist()
        self.assertNotIn(phone, result)
        books2 = pd.read_csv('books.csv')
        new_list = 'Ateret:800:N:S'
        self.assertEqual(books2[books2['title'] == book_data_arr[0]]['waiting_list'].iloc[0], new_list)
        book = pd.read_csv('books.csv')
        book = book[book['title'] != "done_noty"]
        book.to_csv('books.csv', index=False)


if __name__ == '__main__':
    unittest.main()
