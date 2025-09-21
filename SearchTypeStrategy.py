
#This is an abstract base class that defines a common interface for all search strategies.
class SearchTypeStrategy:
    #The search method is meant to be implemented by subclasses to provide specific search functionality.
    def search(self, books, name):
        pass
#Implements the search strategy for searching books by their title.
class NameSearch(SearchTypeStrategy):
    def search(self, books, name):
        return books[books['title'].str.contains(name, na=False, case=True)]

#Implements the search strategy for searching books by their author.
class AuthorSearch(SearchTypeStrategy):
    def search(self, books, name):
        return books[books['author'].str.contains(name, na=False, case=True)]

#Implements the search strategy for searching books by their genre.
class GenreSearch(SearchTypeStrategy):
    def search(self, books, name):
        return books[books['genre'].str.contains(name, na=False, case=True)]

#Implements the search strategy for searching books by year.
class YearSearch(SearchTypeStrategy):
    def search(self, books, name):
        try:
            return books[books['year'].astype(str).str.contains(str(name))]
        except ValueError:
            return books[0:0]

#Implements the search strategy for searching books by is loaned.
class IsLoanedSearch(SearchTypeStrategy):
    def search(self, books, name):
        return books[books['is_loaned'].str.contains(name, na=False, case=True)]

#Implements the search strategy for searching books by copies.
class CopiesSearch(SearchTypeStrategy):
    def search(self, books, name):
        try:
            copies = int(name)
            return books[books['copies'] == copies]
        except ValueError:
            return books[0:0]

#Implements the search strategy for searching books by num of Loaned.
class NumOfLoanedSearch(SearchTypeStrategy):
    def search(self, books, name):
        try:
            num_loaned = int(name)
            return books[books['num_of_loaned'] == num_loaned]
        except ValueError:
            return books[0:0]