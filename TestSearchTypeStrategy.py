import unittest

import pandas as pd

from Book import Book
from Library import Library
from SearchTypeStrategy import *


class MyTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(self):
        self.lib = Library()
        book_data_arr = ["new_title", "new_author", 3, "new_genre", 2030]
        Book.add_book(self.lib, book_data_arr)
        self.books1 = pd.read_csv("books.csv")
        self.books1.loc[self.books1['title'] == book_data_arr[0], 'is_loaned'] = 'No'
        self.books1.loc[self.books1['title'] == book_data_arr[0], 'num_of_loaned'] = 2
        self.books1.to_csv("books.csv", index=False)
        self.books = pd.read_csv("books.csv")


    def test_name_search(self):
        result = NameSearch.search(self.lib ,self.books, 'new_title')
        self.assertEqual(len(result), 1)
        self.assertEqual(result['title'].iloc[0], 'new_title')
        result2 = NameSearch.search(self.lib, self.books, 'n')
        self.assertIn('new_title', result2['title'].values)
        self.assertEqual(len(NameSearch.search(self.lib, self.books, '3')), 0)

    def test_author_search(self):
        result = AuthorSearch.search(self.lib, self.books, 'new_author')
        self.assertEqual(len(result), 1)
        self.assertEqual(result['author'].iloc[0], 'new_author')
        result2 = AuthorSearch.search(self.lib, self.books, 'th')
        self.assertIn('new_title', result2['title'].values)
        self.assertEqual(len(AuthorSearch.search(self.lib, self.books, '78')), 0)

    def test_genre_search(self):
        result = GenreSearch.search(self.lib, self.books, 'new_genre')
        self.assertEqual(len(result), 1)
        self.assertIn('new_title', result['title'].values)
        result2 = GenreSearch.search(self.lib, self.books, 'g')
        self.assertIn('new_title', result2['title'].values)
        self.assertEqual(len(GenreSearch.search(self.lib, self.books, '5')), 0)

    def test_year_search(self):
        result = YearSearch.search(self.lib, self.books, '2030')
        self.assertEqual(len(result), 1)
        self.assertEqual(result['year'].iloc[0], 2030)
        result2 = YearSearch.search(self.lib, self.books, '3')
        self.assertIn('new_title', result2['title'].values)
        self.assertEqual(len(YearSearch.search(self.lib, self.books, 'abc')), 0)


    def test_is_loaned_search(self):
        result = IsLoanedSearch.search(self.lib, self.books, 'No')
        self.assertIn('new_title', result['title'].values)
        result2 = IsLoanedSearch.search(self.lib, self.books, 'o')
        self.assertIn('new_title', result2['title'].values)
        self.assertEqual(len(IsLoanedSearch.search(self.lib, self.books, '9')), 0)


    def test_copies_search(self):
        result = CopiesSearch.search(self.lib, self.books, '3')
        self.assertIn('new_title', result['title'].values)
        self.assertEqual(len(CopiesSearch.search(self.lib, self.books, 'def')), 0)


    def test_num_of_loaned_search(self):
        result = NumOfLoanedSearch.search(self.lib, self.books, '2')
        self.assertIn('new_title', result['title'].values)
        self.assertEqual(len(NumOfLoanedSearch.search(self.lib, self.books, 'lmn')), 0)


if __name__ == '__main__':
    unittest.main()
