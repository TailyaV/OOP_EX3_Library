import json
from os.path import split
from tkinter import messagebox

import pandas as pd

import Log_decorator
from Log_decorator import *
from Notify import *

from SearchBookIterator import SearchBookIterator

"""
Handles the process of returning a borrowed book.
- Updates the loan status, decrements the 'num_of_loaned' field, and modifies the waiting list if applicable.
"""
class Book:
    def __init__(self, title, author, copies, gener, year):
        self.title = title
        self.author = author
        self.copies = copies
        self.gener = gener
        self.year = year

    """
    Handles the process of returning a borrowed book.
    - Updates the loan status, decrements the 'num_of_loaned' field, and modifies the waiting list if applicable.
    """
    @log_message
    def return_book(self , book_data_arr):
        try:
            books = pd.read_csv("books.csv")
            books.fillna("-", inplace=True)
            if len(book_data_arr) == len(books.columns):
                for i, row in books.iterrows():
                    if str(row['title']) == str(book_data_arr[0]) and str(row['author']) == str(book_data_arr[1]) and str(row['is_loaned']) == str(book_data_arr[2]) and int(row['copies']) == int(book_data_arr[3]) and str(row['genre']) == str(book_data_arr[4]) and int(row['year']) == int(book_data_arr[5]) and int(row['num_of_loaned']) == int(book_data_arr[6]) and int(row['time_of_used']) == int(book_data_arr[7]):
                        j = i
                        if int(row['num_of_loaned']) != 0:
                            books.loc[j, 'num_of_loaned'] = int(book_data_arr[6]) - 1
                            if row['is_loaned'] == "Yes":
                                books.loc[j, 'is_loaned'] = "No"
                            if not row['waiting_list'] == "-":
                                new_waiting_list = Book.notify(self, str(row['title']), str(row['waiting_list']))
                                books.loc[j, 'waiting_list'] = new_waiting_list
                            books.to_csv("books.csv", index=False)
                            return True, "book returned successfully"
                        else:
                            messagebox.showwarning("Error", f"'{book_data_arr[0]}' is not borrowed, can't be returned")
                            books.to_csv("books.csv", index=False)
                        break
                return False, "book returned fail"
        except FileNotFoundError:
            print("קובץ ה-CSV לא נמצא.")
            return False, "book returned fail"
        except Exception as e:
            print(e)
            return False, "book returned fail"

    '''
    Searches for books based on a specified category (e.g., title or author).
    - Uses an iterator to retrieve matching books.
    '''
    @log_message
    def search_book(self, category, name):
        try:
            iterator = SearchBookIterator(category, name)
            results = list(iterator)
            if results:
                if category == "title":
                    return True,"Search book " + name +" by name completed successfully", pd.DataFrame(results)
                if category == "author":
                    return True,"Search book " + name +" by author name completed successfully", pd.DataFrame(results)
            if not results:
                messagebox.showwarning("Error", name + " is not available")
                if category == "title":
                    return False,"Search book " + name +" by name completed fail", None
                if category == "author":
                    return False,"Search book " + name +" by author name completed fail", None

            return pd.DataFrame(results)
        except (KeyError, ValueError, FileNotFoundError) as e:
            messagebox.showwarning("Error", f"Error: {e}")
            return None

    '''
    Identifies popular books based on their usage statistics and waiting list size.
    - Books with high usage frequency or long waiting lists are considered popular.
    '''
    def pop_search(self):
        books = pd.read_csv("books.csv")
        books.fillna("-", inplace=True)
        pop = []
        for i, row in books.iterrows():
            if not row['waiting_list'] == "-":
                num = row['waiting_list'].split(',')
                if row['time_of_used'] + len(num) >= 10:
                    pop.append(row)
            else:
                if row['time_of_used'] >= 10:
                    pop.append(row)

        ret_pop = pd.DataFrame(pop)
        return ret_pop

    '''
    Removes a book from the library's inventory if it meets specific criteria.
    - A book can only be removed if it is not currently loaned and has no active loans.
    '''
    @log_message
    def remove_book(self, book_data_arr):
        try:
            books = pd.read_csv("books.csv")
            books.fillna("-", inplace=True)
            if len(book_data_arr) == len(books.columns):
                for i, row in books.iterrows():
                    if str(row['title']) == str(book_data_arr[0]) and str(row['author']) == str(book_data_arr[1]) and str(row['is_loaned']) == str(book_data_arr[2]) and int(row['copies']) == int(book_data_arr[3]) and str(row['genre']) == str(book_data_arr[4]) and int(row['year']) == int(book_data_arr[5]) and int(row['num_of_loaned']) == int(book_data_arr[6]) and int(row['time_of_used']) == int(book_data_arr[7]):
                        if row['is_loaned'] == "No" and row['num_of_loaned'] == 0:
                            j = i
                            books.drop(j, inplace=True)
                            books.to_csv("books.csv", index=False)
                            return True, "book removed successfully"
                        else:
                            messagebox.showwarning("Error", f"'{book_data_arr[0]}' is borrow, can't be removed")
                            books.to_csv("books.csv", index=False)
                        break
                return False, "book removed fail"
        except FileNotFoundError:
            print("קובץ ה-CSV לא נמצא.")
            return False, "book removed fail"
        except Exception as e:
            print(e)
            return False, "book removed fail"
    '''
    Adds a new book to the library's inventory.
    - Checks for duplicates before adding the book.
    '''
    @log_message
    def add_book(self, book_data_arr):
        books = pd.read_csv("books.csv")
        books.fillna("-", inplace=True)
        try:
            for i, row in books.iterrows():
                if str(row['title']) == str(book_data_arr[0]) and str(row['author']) == str(book_data_arr[1]) and int(
                        row['copies']) == int(book_data_arr[2]) and str(row['genre']) == str(book_data_arr[3]) and int(
                        row['year']) == int(book_data_arr[4]):
                    messagebox.showwarning("Error", f"'{book_data_arr[0]}' is already exist")
                    books.to_csv("books.csv", index=False)
                    return False, "book added fail"
            new_data = [book_data_arr[0], book_data_arr[1], 'No', int(book_data_arr[2]), book_data_arr[3],
                        int(book_data_arr[4]), int(0), 0, '-']
            books.loc[len(books)] = new_data
            books.to_csv("books.csv", index=False)
            return True, "book added successfully"
        except Exception as e:
            print(e)
            return False, "book added fail"

    '''
    Increases the number of copies for an existing book in the library.
    - Updates the waiting list if applicable.
    '''
    @log_message
    def add_exist_book(self, book_data_arr):
        books = pd.read_csv("books.csv")
        books.fillna("-", inplace=True)
        for i, row in books.iterrows():
            if str(row['title']) == str(book_data_arr[0]) and str(row['author']) == str(book_data_arr[1]) and str(row['is_loaned']) == str(book_data_arr[2]) and int(row['copies']) == int(book_data_arr[3]) and str(row['genre']) == str(book_data_arr[4]) and int(row['year']) == int(book_data_arr[5]) and int(row['num_of_loaned']) == int(book_data_arr[6]) and int(row['time_of_used']) == int(book_data_arr[7]):
                temp_title = str(book_data_arr[0])
                books.loc[books['title'] == temp_title, 'copies'] = int(row['copies']) + 1
                if row['is_loaned'] == "Yes":
                    books.loc[i, 'is_loaned'] = "No"
                if not row["waiting_list"] == "-":
                    new_waiting_list = Book.notify(self, str(row['title']), str(row['waiting_list']))
                    books.loc[i, 'waiting_list'] = new_waiting_list
                books.to_csv("books.csv", index=False)
                return True, "book added successfully"
        books.to_csv("books.csv", index=False)
        messagebox.showwarning("Error", f"Adding '{book_data_arr[0]}' failed")
        return False, "book added fail"

    '''
    Processes the borrowing of a book by a user.
    - Updates the loan status, usage count, and manages the waiting list.
    '''
    @log_message
    def borrow_book(self, book_data_arr):
        books = pd.read_csv("books.csv")
        books.fillna("-", inplace=True)
        for i, row in books.iterrows():
            if str(row['title']) == str(book_data_arr[0]) and str(row['author']) == str(book_data_arr[1]) and str(
                    row['is_loaned']) == str(book_data_arr[2]) and int(row['copies']) == int(book_data_arr[3]) and str(
                    row['genre']) == str(book_data_arr[4]) and int(row['year']) == int(book_data_arr[5]) and int(
                    row['num_of_loaned']) == int(book_data_arr[6]) and int(row['time_of_used']) == int(
                    book_data_arr[7]):
                temp_title = str(book_data_arr[0])
                if row['is_loaned'] == "No":
                    if not row['waiting_list'] == "-":
                        num = row['waiting_list'].split(',')
                        user_data = num[0].split(':')
                        if len(user_data) == 4:
                            if len(num) == 1:
                                num.pop(0)
                                books.loc[books['title'] == temp_title, 'waiting_list'] = "-"
                            else:
                                num.pop(0)
                            books.loc[i, 'waiting_list'] = ','.join(num)
                        else:
                            messagebox.showwarning("Error",
                                                   f"'{book_data_arr[0]}' can't be borrowed by users not from waiting list")
                            books.to_csv("books.csv", index=False)
                            return False, "book borrowed fail"
                    books.loc[books['title'] == temp_title, 'num_of_loaned'] = int(row['num_of_loaned']) + 1
                    if int(row['num_of_loaned']) + 1 == int(row['copies']):
                        books.loc[books['title'] == temp_title, 'is_loaned'] = 'Yes'
                    books.loc[books['title'] == temp_title, 'time_of_used'] = int(row['time_of_used']) + 1
                    books.to_csv("books.csv", index=False)
                    return True, "book borrowed successfully"
                else:
                    return False, "book borrowed fail"
        books.to_csv("books.csv", index=False)
        messagebox.showwarning("Error", f"'{book_data_arr[0]}' can't be borrowed")
        return False, "book borrowed fail"

    '''
    Adds a user to the waiting list for a specific book.
    '''
    def user_to_list(self, user_name, user_password, book_data_arr):
        books = pd.read_csv("books.csv")
        books.fillna("-", inplace=True)
        temp_title = str(book_data_arr[0])
        user = str(user_name) + ":" + str(user_password)
        for i, row in books.iterrows():
            if str(row['title']) == str(book_data_arr[0]) and str(row['author']) == str(book_data_arr[1]) and str(
                    row['is_loaned']) == str(book_data_arr[2]) and int(row['copies']) == int(book_data_arr[3]) and str(
                row['genre']) == str(book_data_arr[4]) and int(row['year']) == int(book_data_arr[5]) and int(
                row['num_of_loaned']) == int(book_data_arr[6]) and int(row['time_of_used']) == int(book_data_arr[7]):
                if row['waiting_list'] == "-":
                    books.loc[books['title'] == temp_title, 'waiting_list'] = user
                else:
                    books.loc[books['title'] == temp_title, 'waiting_list'] = row['waiting_list'] + "," + user
        books.to_csv("books.csv", index = False)

    """
    Notifies the next user in the waiting list about the availability of a book.
    - Updates the waiting list to mark the notification status.
    """
    def notify(self, book: str, waiting_list: str):
        if waiting_list:
            num = waiting_list.split(',')
            for i, user in enumerate(num):
                user_details = user.split(":")
                if len(user_details) == 2:
                    user_name = user_details[0]
                    user_phone = user_details[1]
                    massage = book + " waiting for him."
                    Notify(user_name, user_phone, book, massage)
                    num[i] = user + ":N"
                    waiting_list = ','.join(num)
                    return waiting_list
            else:
                return waiting_list



