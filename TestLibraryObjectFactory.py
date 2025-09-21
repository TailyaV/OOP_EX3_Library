import unittest
from Library_object_factory import Library_object_factory
from Book import Book

class TestLibraryObjectFactory(unittest.TestCase):
    """
    Unit tests for the Library_object_factory class.
    
    These tests cover object creation functionality 
    for library objects.
    """

    def setUp(self):
        """
        Prepare test environment before each test case.
        
        Initialize the object factory.
        """
        self.factory = Library_object_factory()

    def test_book_creation(self):
        """
        Test successful book creation using the factory.
        
        Verifies that:
        - A book object can be created
        - Book attributes are set correctly
        """
        book = self.factory.library_factory(
            "Book", 
            "Test Title", 
            "Test Author", 
            5, 
            "Fiction", 
            2023
        )
        
        # Verify book attributes
        self.assertIsInstance(book, Book)
        self.assertEqual(book.title, "Test Title")
        self.assertEqual(book.author, "Test Author")
        self.assertEqual(book.copies, 5)
        self.assertEqual(book.gener, "Fiction")
        self.assertEqual(book.year, 2023)

    def test_minimal_book_creation(self):
        """
        Test book creation with minimal required parameters.
        
        Verifies that a book can be created with just the basic information.
        """
        book = self.factory.library_factory(
            "Book", 
            "Minimal Title", 
            "Minimal Author", 
            1, 
            "Unknown", 
            2023
        )
        
        # Verify minimal book attributes
        self.assertIsInstance(book, Book)
        self.assertEqual(book.title, "Minimal Title")
        self.assertEqual(book.author, "Minimal Author")

    def test_book_creation_with_special_characters(self):
        """
        Test book creation with special characters in attributes.
        
        Ensures that books can be created with complex titles, 
        authors, and genres.
        """
        book = self.factory.library_factory("Book", "Title with @#$% Special Chars", "Author with 123 Numbers", 2, "Sci-Fi/Fantasy", 2024)
        
        # Verify book attributes with special characters
        self.assertIsInstance(book, Book)
        self.assertEqual(book.title, "Title with @#$% Special Chars")
        self.assertEqual(book.author, "Author with 123 Numbers")
        self.assertEqual(book.gener, "Sci-Fi/Fantasy")

if __name__ == '__main__':
    unittest.main()
