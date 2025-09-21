import pandas as pd

import Log_decorator
from SearchTypeStrategy import *
'''
The SearchBookIterator class is designed to allow searching for books in a CSV file (books.csv) based on various categories like title, author, genre, etc.
and to iterate over the search results. It uses the Iterator design pattern to allow easy iteration through the search results.
'''
class SearchBookIterator:
    def __init__(self, category, name):
        try:
            self.books = pd.read_csv("books.csv")
        except FileNotFoundError:
            if category == "title": #***
                Log_decorator.log_action("Search book " + name +" by name completed fail")
            if category == "author": #***
                Log_decorator.log_action("Search book " + name +" by author name completed fail")
            raise FileNotFoundError("CSV file not found")

        # Define the valid search categories
        valid_categories = ["title", "author", "genre", "year", "is_loaned", "copies", "num_of_loaned"]
        if category not in valid_categories:
            # Log failure and raise an error if the category is invalid
            if category == "title":
                Log_decorator.log_action("Search book " + name +" by name completed fail")
            if category == "author":
                Log_decorator.log_action("Search book " + name +" by author name completed fail")
            raise ValueError(f"Invalid category, the options are: {', '.join(valid_categories)}")

        self.name = name
        self.category = category
        self.strategy = self.choose_strategy(category)  # Choose the search strategy based on the category
        self.rows = self.strategy.search(self.books, self.name) # Perform the search and store the result in 'self.rows'
        self.index = 0

    def choose_strategy(self, category):
        # Map the category to the appropriate search strategy
        strategy_map = {'title': NameSearch(),'author': AuthorSearch(),'genre': GenreSearch(),'year': YearSearch(),'is_loaned': IsLoanedSearch(),'copies': CopiesSearch(),'num_of_loaned': NumOfLoanedSearch()}
        return strategy_map.get(category)

    def __iter__(self):
        return self

    # Return the next row in the result or stop iteration if the end is reached
    def __next__(self):
        if self.index < len(self.rows):
            row = self.rows.iloc[self.index]
            self.index += 1
            return row
        raise StopIteration