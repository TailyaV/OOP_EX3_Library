import logging
import unittest
import pandas as pd
from Book import Book
from Library import Library


class MyTestCase(unittest.TestCase):
    def setUp(self):
        self.lib = Library()
        self.book_data = ["name", "author", "No", 3, "genre", 2024, 0, 0, "-"]

    def test_return_book(self):
        book_data_arr = ["name", "author", 3, "genre", 2024]
        Book.add_book(self.lib, book_data_arr)
        Book.borrow_book(self.lib, self.book_data)
        books = pd.read_csv("books.csv")
        num = books[books['title'] == 'name']['num_of_loaned'].iloc[0]
        n_name = books[books['title'] == book_data_arr[0]]['title'].iloc[0]
        n_author = books[books['title'] == book_data_arr[0]]['author'].iloc[0]
        n_i_l = books[books['title'] == book_data_arr[0]]['is_loaned'].iloc[0]
        n_copy = books[books['title'] == book_data_arr[0]]['copies'].iloc[0]
        n_genre = books[books['title'] == book_data_arr[0]]['genre'].iloc[0]
        n_year = books[books['title'] == book_data_arr[0]]['year'].iloc[0]
        n_loaned = books[books['title'] == book_data_arr[0]]['num_of_loaned'].iloc[0]
        n_t_u = books[books['title'] == book_data_arr[0]]['time_of_used'].iloc[0]
        n_w_l = books[books['title'] == book_data_arr[0]]['waiting_list'].iloc[0]
        book_data2 = [n_name, n_author, n_i_l, n_copy, n_genre, n_year, n_loaned,n_t_u, n_w_l]
        Book.return_book(self.lib, book_data2)
        books2 = pd.read_csv("books.csv")
        self.assertEqual(num - 1, books2[books2['title'] == 'name']['num_of_loaned'].iloc[0])
        self.assertEqual(1, books2[books2['title'] == book_data_arr[0]]['time_of_used'].iloc[0])
        self.assertFalse(Book.return_book(self.lib, self.book_data))
        book = pd.read_csv('books.csv')
        book = book[book['title'] != "name"]
        book.to_csv('books.csv', index=False)

    def test_search_book(self):
        book_data_arr = ["mybook", "author", 3, "Fantasy", 1999]
        b = Book("mybook", "author", 3, "Fantasy", 1999)
        Book.add_book(self.lib, book_data_arr)
        books = pd.read_csv("books.csv")
        name = books[books['title'] == book_data_arr[0]]['genre'].iloc[0]
        category = 'genre'
        category_books = Book.search_book(self.lib,category, name)
        category_books2 = Book.search_book(self.lib, category, "n")
        list_t = category_books['title'].tolist()
        list_t2 = category_books2['title'].tolist()
        self.assertIn(book_data_arr[0], list_t)
        self.assertIn(book_data_arr[0], list_t2)
        self.assertFalse(Book.search_book(self.lib, "title", "no_name"))
        book = pd.read_csv('books.csv')
        book = book[book['title'] != "mybook"]
        book.to_csv('books.csv', index=False)

    def test_pop_search(self):
        book_data_arr = ["popBook", "author", 3, "Fantasy", 1999]
        Book.add_book(self.lib, book_data_arr)
        books = pd.read_csv("books.csv")
        books.loc[books['title'] == book_data_arr[0], 'time_of_used'] = 10
        books.to_csv("books.csv", index=False)
        result = Book.pop_search(self.lib)
        list_t = result['title'].tolist()
        books = pd.read_csv("books.csv")
        books.loc[books['title'] == book_data_arr[0], 'time_of_used'] = 4
        books.to_csv("books.csv", index=False)
        result2 = Book.pop_search(self.lib)
        list_t2 = result2['title'].tolist()
        self.assertIn(book_data_arr[0], list_t)
        self.assertNotIn(book_data_arr[0], list_t2)
        book = pd.read_csv('books.csv')
        book = book[book['title'] != "popBook"]
        book.to_csv('books.csv', index=False)

    def test_remove_book(self):
        book_data_arr = ["remove", "author", 3, "Fantasy", 1999]
        Book.add_book(self.lib, book_data_arr)
        books1 = pd.read_csv("books.csv")
        books1.loc[books1['title'] == book_data_arr[0], 'title'] = 'new_name'
        books1.to_csv("books.csv", index=False)
        books = pd.read_csv("books.csv")
        title = 'new_name'
        n_name = books[books['title'] == title]['title'].iloc[0]
        n_author = books[books['title'] == title]['author'].iloc[0]
        n_i_l = books[books['title'] == title]['is_loaned'].iloc[0]
        n_copy = books[books['title'] == title]['copies'].iloc[0]
        n_genre = books[books['title'] == title]['genre'].iloc[0]
        n_year = books[books['title'] == title]['year'].iloc[0]
        n_loaned = books[books['title'] == title]['num_of_loaned'].iloc[0]
        n_t_u = books[books['title'] == title]['time_of_used'].iloc[0]
        n_w_l = books[books['title'] == title]['waiting_list'].iloc[0]
        book_data2 = [n_name, n_author, n_i_l, n_copy, n_genre, n_year, n_loaned, n_t_u, n_w_l]
        book_data_fail = ["no_name", n_author, n_i_l, n_copy, n_genre, n_year, n_loaned, n_t_u, n_w_l]
        Book.remove_book(self.lib, book_data2)
        books2 = pd.read_csv("books.csv")
        result = books2['title'].tolist()
        self.assertNotIn(book_data_arr[0], result)
        self.assertFalse(Book.remove_book(self.lib, book_data_fail))
        book = pd.read_csv('books.csv')
        book = book[book['title'] != "remove"]
        book.to_csv('books.csv', index=False)

    def test_add_book(self):
        book_data_arr = ["add_book", "author", 11, "genre", 2024]
        book_data_arr_fail = ["add_book", "author", "copies", "genre", 2024]
        Book.add_book(self.lib, book_data_arr)
        books = pd.read_csv("books.csv")
        result = books['title'].tolist()
        self.assertIn(book_data_arr[0], result)
        self.assertFalse(Book.add_book(self.lib, book_data_arr))
        self.assertFalse(Book.add_book(self.lib, book_data_arr_fail))
        book = pd.read_csv('books.csv')
        book = book[book['title'] != "add_book"]
        book.to_csv('books.csv', index=False)

    def test_add_exist_book(self):
        book_data_arr = ["add_book", "author", 3, "genre", 2024]
        Book.add_book(self.lib, book_data_arr)
        books = pd.read_csv("books.csv")
        books.loc[books['title'] == book_data_arr[0], 'time_of_used'] = 12
        books.to_csv("books.csv", index=False)
        copies = books[books['title'] == book_data_arr[0]]['copies'].iloc[0]
        n_name = books[books['title'] == book_data_arr[0]]['title'].iloc[0]
        n_author = books[books['title'] == book_data_arr[0]]['author'].iloc[0]
        n_i_l = books[books['title'] == book_data_arr[0]]['is_loaned'].iloc[0]
        n_copy = books[books['title'] == book_data_arr[0]]['copies'].iloc[0]
        n_genre = books[books['title'] == book_data_arr[0]]['genre'].iloc[0]
        n_year = books[books['title'] == book_data_arr[0]]['year'].iloc[0]
        n_loaned = books[books['title'] == book_data_arr[0]]['num_of_loaned'].iloc[0]
        n_t_u = books[books['title'] == book_data_arr[0]]['time_of_used'].iloc[0]
        n_w_l = books[books['title'] == book_data_arr[0]]['waiting_list'].iloc[0]
        book_data = [n_name, n_author, n_i_l, n_copy, n_genre, n_year, n_loaned, n_t_u, n_w_l]
        book_data_fail = ["no name", n_author, n_i_l, n_copy, n_genre, n_year, n_loaned, n_t_u, n_w_l]
        Book.add_exist_book(self.lib, book_data)
        books2 = pd.read_csv("books.csv")
        self.assertEqual(copies + 1, books2[books2['title'] == n_name]['copies'].iloc[0])
        self.assertFalse(Book.add_exist_book(self.lib, book_data_fail))
        book = pd.read_csv('books.csv')
        book = book[book['title'] != "add_book"]
        book.to_csv('books.csv', index=False)

    def test_borrow_book(self):
        book_data_arr = ["borrow_book", "author", 3, "genre", 2024]
        Book.add_book(self.lib, book_data_arr)
        books = pd.read_csv("books.csv")
        num_loand = books[books['title'] == book_data_arr[0]]['num_of_loaned'].iloc[0]
        n_name = books[books['title'] == book_data_arr[0]]['title'].iloc[0]
        n_author = books[books['title'] == book_data_arr[0]]['author'].iloc[0]
        n_i_l = books[books['title'] == book_data_arr[0]]['is_loaned'].iloc[0]
        n_copy = books[books['title'] == book_data_arr[0]]['copies'].iloc[0]
        n_genre = books[books['title'] == book_data_arr[0]]['genre'].iloc[0]
        n_year = books[books['title'] == book_data_arr[0]]['year'].iloc[0]
        n_loaned = books[books['title'] == book_data_arr[0]]['num_of_loaned'].iloc[0]
        n_t_u = books[books['title'] == book_data_arr[0]]['time_of_used'].iloc[0]
        n_w_l = books[books['title'] == book_data_arr[0]]['waiting_list'].iloc[0]
        book_data = [n_name, n_author, n_i_l, n_copy, n_genre, n_year, n_loaned, n_t_u, n_w_l]
        Book.borrow_book(self.lib, book_data)
        books2 = pd.read_csv("books.csv")
        self.assertEqual(num_loand + 1, books2[books2['title'] == n_name]['num_of_loaned'].iloc[0])
        books2.loc[books2['title'] == book_data_arr[0], 'is_loaned'] = 'Yes'
        books2.loc[books2['title'] == book_data_arr[0], 'copies'] = 2
        books2.loc[books2['title'] == book_data_arr[0], 'num_of_loaned'] = 2
        books2.to_csv("books.csv", index=False)
        book_data_fail = [n_name, n_author, 'Yes', 2, n_genre, n_year, 2, n_t_u, n_w_l]
        self.assertFalse(Book.borrow_book(self.lib, book_data_fail))
        book = pd.read_csv('books.csv')
        book = book[book['title'] != "borrow_book"]
        book.to_csv('books.csv', index=False)

    def test_user_to_list(self):
        book_data_arr = ["user_to_list", "author", 3, "genre", 2024]
        Book.add_book(self.lib, book_data_arr)
        books = pd.read_csv("books.csv")
        waiting_list = books[books['title'] == book_data_arr[0]]['waiting_list'].iloc[0]
        n_name = books[books['title'] == book_data_arr[0]]['title'].iloc[0]
        n_author = books[books['title'] == book_data_arr[0]]['author'].iloc[0]
        n_i_l = books[books['title'] == book_data_arr[0]]['is_loaned'].iloc[0]
        n_copy = books[books['title'] == book_data_arr[0]]['copies'].iloc[0]
        n_genre = books[books['title'] == book_data_arr[0]]['genre'].iloc[0]
        n_year = books[books['title'] == book_data_arr[0]]['year'].iloc[0]
        n_loaned = books[books['title'] == book_data_arr[0]]['num_of_loaned'].iloc[0]
        n_t_u = books[books['title'] == book_data_arr[0]]['time_of_used'].iloc[0]
        n_w_l = books[books['title'] == book_data_arr[0]]['waiting_list'].iloc[0]
        book_data = [n_name, n_author, n_i_l, n_copy, n_genre, n_year, n_loaned, n_t_u, n_w_l]
        name = "taliya"
        phone = 97254
        add_to_list = 'taliya:97254'
        Book.user_to_list(self.lib, name, phone, book_data)
        books2 = pd.read_csv("books.csv")
        self.assertNotEqual(waiting_list, books2[books2['title'] == n_name]['waiting_list'].iloc[0])
        self.assertEqual(add_to_list, books2[books2['title'] == n_name]['waiting_list'].iloc[0])
        row = books2[books2['title'] == n_name]
        row_arr = row.values[0]
        self.assertIn(add_to_list, row_arr)
        book = pd.read_csv('books.csv')
        book = book[book['title'] != "user_to_list"]
        book.to_csv('books.csv', index=False)

    def test_notify(self):
        book_data_arr = ["notify", "author", 11, "genre", 2024]
        Book.add_book(self.lib, book_data_arr)
        books = pd.read_csv("books.csv")

        n_name = books[books['title'] == book_data_arr[0]]['title'].iloc[0]
        n_author = books[books['title'] == book_data_arr[0]]['author'].iloc[0]
        n_i_l = books[books['title'] == book_data_arr[0]]['is_loaned'].iloc[0]
        n_copy = books[books['title'] == book_data_arr[0]]['copies'].iloc[0]
        n_genre = books[books['title'] == book_data_arr[0]]['genre'].iloc[0]
        n_year = books[books['title'] == book_data_arr[0]]['year'].iloc[0]
        n_loaned = books[books['title'] == book_data_arr[0]]['num_of_loaned'].iloc[0]
        n_t_u = books[books['title'] == book_data_arr[0]]['time_of_used'].iloc[0]
        n_w_l = books[books['title'] == book_data_arr[0]]['waiting_list'].iloc[0]
        book_data = [n_name, n_author, n_i_l, n_copy, n_genre, n_year, n_loaned, n_t_u, n_w_l]
        name = "taliya"
        phone = 97254
        Book.user_to_list(self.lib, name, phone, book_data)
        books2 = pd.read_csv("books.csv")
        waiting_list = books2[books2['title'] == n_name]['waiting_list'].iloc[0]
        func_w_l = Book.notify(self.lib, n_name, waiting_list)
        books2.loc[books2['title'] == book_data_arr[0], 'waiting_list'] = func_w_l
        books2.to_csv("books.csv", index=False)
        add_to_list = 'taliya:97254:N'
        books3 = pd.read_csv("books.csv")
        self.assertEqual(add_to_list, books3[books3['title'] == n_name]['waiting_list'].iloc[0])
        row = books2[books2['title'] == n_name]
        row_arr = row.values[0]
        self.assertIn(add_to_list, row_arr)
        notify = pd.read_csv('notify.csv')
        notify = notify[notify['massage'] != "notify waiting for him."]
        notify.to_csv('notify.csv', index=False)
        book = pd.read_csv('books.csv')
        book = book[book['waiting_list'] != "taliya:97254:N"]
        book.to_csv('books.csv', index=False)

if __name__ == '__main__':
    unittest.main()
