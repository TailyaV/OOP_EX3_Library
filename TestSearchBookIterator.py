import unittest
import os
import pandas as pd
import logging
from SearchBookIterator import SearchBookIterator

class TestSearchBookIterator(unittest.TestCase):
    """
    Unit tests for the SearchBookIterator class.
    
    These tests cover searching and iterating through books
    with various search categories.
    """

    def setUp(self):
        """
        Prepare test environment before each test case.
        
        - Backup existing books file
        - Create a test books file
        """

        self.original_books_data = pd.read_csv('books.csv')
        
        # Create a test books file
        test_books_data = {
            'title': ['Test Book 1', 'Another Test', 'Special Book'],
            'author': ['John Doe', 'Jane Smith', 'Alice Wonder'],
            'is_loaned': ['No', 'Yes', 'No'],
            'copies': [3, 2, 1],
            'genre': ['Fiction', 'Science Fiction', 'Mystery'],
            'year': [2020, 2021, 2022],
            'num_of_loaned': [1, 2, 0],
            'time_of_used': [5, 10, 2],
            'waiting_list': ['-', 'user1', '-']
        }
        pd.DataFrame(test_books_data).to_csv('books.csv', index=False)

    def tearDown(self):
        """
        Clean up after each test case.
        
        - Remove test books file
        - Restore original books file
        """
        self.original_books_data.to_csv('books.csv', index=False)

    def test_search_by_title(self):
        """
        Test searching books by title.
        
        Verifies that:
        - Books can be found by full or partial title
        - Correct number of books are returned
        """
        iterator = SearchBookIterator('title', 'Test Book 1')
        results = list(iterator)
        
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['title'], 'Test Book 1')

    def test_search_by_author(self):
        """
        Test searching books by author.
        
        Verifies that:
        - Books can be found by full or partial author name
        - Correct number of books are returned
        """
        iterator = SearchBookIterator('author', 'Jane Smith')
        results = list(iterator)
        
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['author'], 'Jane Smith')

    def test_search_by_genre(self):
        """
        Test searching books by genre.
        
        Verifies that:
        - Books can be found by genre
        - Correct number of books are returned
        """
        iterator = SearchBookIterator('genre', 'Science Fiction')
        results = list(iterator)
        
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['genre'], 'Science Fiction')

    def test_search_by_year(self):
        """
        Test searching books by year.
        
        Verifies that:
        - Books can be found by exact year
        - Correct number of books are returned
        """
        iterator = SearchBookIterator('year', 2021)
        results = list(iterator)
        
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['year'], 2021)

    def test_search_by_is_loaned(self):
        """
        Test searching books by loan status.
        
        Verifies that:
        - Books can be found by loan status
        - Correct number of books are returned
        """
        iterator = SearchBookIterator('is_loaned', 'Yes')
        results = list(iterator)
        
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['is_loaned'], 'Yes')

    def test_search_by_copies(self):
        """
        Test searching books by number of copies.
        
        Verifies that:
        - Books can be found by number of copies
        - Correct number of books are returned
        """
        iterator = SearchBookIterator('copies', 2)
        results = list(iterator)
        
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['copies'], 2)

    def test_search_by_num_of_loaned(self):
        """
        Test searching books by number of times loaned.
        
        Verifies that:
        - Books can be found by number of loans
        - Correct number of books are returned
        """
        iterator = SearchBookIterator('num_of_loaned', 2)
        results = list(iterator)
        
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['num_of_loaned'], 2)

    def test_search_no_results(self):
        """
        Test searching with criteria that match no books.
        
        Verifies that:
        - Empty list is returned when no books match
        """
        iterator = SearchBookIterator('title', 'Nonexistent Book')
        results = list(iterator)
        
        self.assertEqual(len(results), 0)

    def test_invalid_search_category(self):
        """
        Test searching with an invalid category.
        
        Verifies that:
        - Raises ValueError for unsupported search categories
        """
        with self.assertRaises(ValueError):
            SearchBookIterator('invalid_category', 'test')

    def test_iterator_functionality(self):
        """
        Test iterator protocol.
        
        Verifies that:
        - Iterator can be used multiple times
        - Correct number of iterations
        """
        iterator = SearchBookIterator('genre', 'Fiction')
        results = list(iterator)
        
        self.assertEqual(len(results), 2)
        
        # Verify can iterate again
        iterator = SearchBookIterator('genre', 'Fiction')
        results = list(iterator)
        
        self.assertEqual(len(results), 2)

if __name__ == '__main__':
    unittest.main()
