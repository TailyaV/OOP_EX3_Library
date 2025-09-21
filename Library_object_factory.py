from Book import Book
'''
we created factory that include only book option but if necessary allows also option of creating other library objects such as movies
'''
class Library_object_factory:
    def library_factory(self, object_type,  title, author, copies, gener, year):
        if object_type == "Book":
            return Book(title, author, copies, gener, year)
