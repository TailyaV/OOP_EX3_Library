import tkinter as tk
from tkinter import ttk

import Log_decorator
from Librarian import *
from Book import *
from Library import *
from Library_object_factory import *
from Log_decorator import *


class GUI:
    """
    A graphical user interface class for a library management system.
    Handles user authentication, book management, and library operations through a visual interface.

    The GUI provides functionality for:
    - User login and registration
    - Book searching and management
    - Book lending and returns
    - Notifications handling
    - Category-based book viewing
    """
    __lib = None

    def __init__(self, lib):
        """
        Initialize the GUI with a library instance.

        Args:
            lib: Library instance to manage
        """
        self.__lib = lib
        self.GUI_start()

    def GUI_start(self):
        """
        Creates and displays the main application window.
        Sets up the initial window size and launches the entry window.
        """
        root = tk.Tk()
        root.geometry("700x700")
        root.title("Library management system")
        self.entry_window(root)
        root.mainloop()

    def entry_window(self, root):
        """
        Creates the initial entry window with login and register buttons.

        Args:
            root: The main Tkinter window
        """
        # Create main frame with pink background
        frame = tk.Frame(root, bd=2, relief="solid", padx=100, pady=50, bg="#FFC0CB")
        frame.place(relx=0.5, rely=0.5, anchor="center")

        # Create login and register buttons
        button_log = tk.Button(frame, text="Login",
                               command=lambda t="Login": self.comand_foctory(root, frame, t),
                               foreground="white", background="green", justify="center", width=15)
        button_log.pack(pady=10)

        button_reg = tk.Button(frame, text="Register",
                               command=lambda t="Register": self.comand_foctory(root, frame, t),
                               foreground="white", background="green", justify="center", width=15)
        button_reg.pack(pady=10)

    @log_message
    def system_start(self, root, frame, user_name, password):
        """
        Handles user login verification and system access.

        Args:
            root: The main Tkinter window
            frame: Current frame being displayed
            user_name: Input username
            password: Input password

        Returns:
            tuple: (bool, str) Success status and message
        """
        if Librarian.legal_user(self.__lib, user_name, password):
            print(f"{user_name} successfully logged in")
            self.main_desktop(root, frame)
            return True, "logged in successfully"
        else:
            messagebox.showwarning("Error", "Username or password is incorrect")
            return False, "logged in fail"

    def main_desktop(self, root, frame):
        """
        Creates the main application interface after successful login.
        Displays search functionality and navigation buttons.

        Args:
            root: The main Tkinter window
            frame: Previous frame to be replaced
        """
        # Remove previous frame and create main window
        frame.destroy()
        main_window = tk.Frame(root, bg="#FFC0CB", width=700, height=700)
        main_window.place(relx=0.5, rely=0.5, anchor="center")

        # Create search interface
        search_back = tk.Frame(main_window, bg="white", padx=80, pady=30, relief="solid")
        search_back.place(relx=0.5, rely=0.5, anchor="center")

        # Setup search options dropdown
        search_options = ["title", "author", "genre", "year", "is_loaned", "copies", "num_of_loaned"]
        search_combobox = ttk.Combobox(search_back, values=search_options, state="readonly",
                                       font=("Arial", 13), width=15)
        search_combobox.set("Select search type")
        search_combobox.pack(pady=5)

        # Create search entry and button
        entry_search = tk.Entry(search_back, font=("Arial", 13), width=15, relief="solid")
        entry_search.pack(pady=5)

        search_bd = tk.Button(search_back, text="Search Book:",
                              command=lambda: self.search_action(root, frame, search_combobox.get(),
                                                                 entry_search.get()),
                              bd=2, relief="solid", bg="white", width=10)
        search_bd.pack(pady=5)

        # Create top navigation buttons
        top_frame = tk.Frame(main_window, bg="#FFC0CB")
        top_frame.place(x=350, y=0, anchor="n")
        temp = ["View Books", "Popular Books", "Add New Book", "Notifications"]
        for text in temp:
            button = tk.Button(top_frame, text=text,
                               command=lambda t=text: self.comand_foctory(root, main_window, t),
                               bg="white", width=12, height=5)
            button.pack(pady=3, padx=3, side="left")

        # Create logout button
        exit_button = tk.Button(main_window, text="Logout",
                                command=lambda: self.exit_faction(root),
                                bg="white", width=12, height=5)
        exit_button.place(x=0, y=700, anchor="sw")

    def search_action(self, root, frame, category, name):
        """
        Performs a book search based on given criteria and displays results.

        Args:
            root: The main Tkinter window
            frame: Current frame being displayed
            category: Search category (e.g., title, author, genre)
            name: Search term
        """
        data = Book.search_book(self.__lib, category, name)
        if data is not None:
            # Create new window for search results
            search_root = tk.Tk()
            search_root.geometry("500x500")
            search_frame = ttk.Treeview(search_root, columns=list(data.columns), show="headings")
            search_frame.pack(fill=tk.BOTH, expand=True)

            # Configure columns and populate data
            for column in data.columns:
                search_frame.heading(column, text=column)
                search_frame.column(column, anchor="center")
            for r, row in data.iterrows():
                search_frame.insert('', 'end', values=row.tolist())

            # Bind selection event
            search_frame.bind("<<TreeviewSelect>>",
                              lambda event: self.select_book(event, search_frame, search_frame))

    @log_message
    def comand_foctory(self, root, frame, text):
        """
        Factory method to handle different command actions in the GUI.
        Processes various button commands and creates appropriate windows/forms.

        Args:
            root: The main Tkinter window
            frame: Current frame being displayed
            text: Command type to process

        Returns:
            tuple: (bool, str) Success status and message for logged actions
        """
        if text == "Register" or text == "Login":
            # Create registration/login window
            register_window = tk.Frame(root, bg="#FFC0CB", width=700, height=700)
            register_window.place(relx=0.5, rely=0.5, anchor="center")

            register_frame = tk.Frame(register_window, bd=2, relief="solid", padx=100, pady=50, bg="#FFC0CB")
            register_frame.place(relx=0.5, rely=0.5, anchor="center")

            # Add back button
            back_button = tk.Button(register_window, text="Back",
                                    command=lambda: self.back(root, register_window, "entry_window"),
                                    bg="white", width=12, height=5)
            back_button.place(x=0, y=700, anchor="sw")

            # Create username/password entry fields
            username_label = tk.Label(register_frame, text="User name:")
            username_label.pack()
            entry_user_name = tk.Entry(register_frame, font=("Arial", 20), width=20)
            entry_user_name.pack(pady=5)

            password_label = tk.Label(register_frame, text="User Password:")
            password_label.pack()
            entry_user_password = tk.Entry(register_frame, font=("Arial", 20), width=20)
            entry_user_password.pack(pady=5)

            # Create appropriate action button based on mode
            if text == "Register":
                button_save = tk.Button(register_frame, text="Save",
                                        command=lambda: self.register(root, register_frame,
                                                                      entry_user_name.get(),
                                                                      entry_user_password.get()),
                                        foreground="white", background="green",
                                        justify="center", width=15)
                button_save.pack(pady=10)
            else:
                button_log = tk.Button(register_frame, text="Login",
                                       command=lambda: self.system_start(root, register_frame,
                                                                         entry_user_name.get(),
                                                                         entry_user_password.get()),
                                       foreground="white", background="green",
                                       justify="center", width=15)
                button_log.pack(pady=10)
            return True

        elif text == "Popular Books":
            # Display popular books window
            p = Book.pop_search(self.__lib)
            if p is not None:
                pop_root = tk.Tk()
                pop_root.geometry("500x500")
                p_frame = ttk.Treeview(pop_root, columns=list(p.columns), show="headings")

                # Configure columns and populate data
                for column in p.columns:
                    p_frame.heading(column, text=column)
                    p_frame.column(column, width=80, anchor=tk.W)
                for r, row in p.iterrows():
                    p_frame.insert('', 'end', values=row.tolist())

                p_frame.pack(fill=tk.BOTH, expand=True)
                p_frame.bind("<<TreeviewSelect>>",
                             lambda event: self.select_book(event, p_frame, pop_root))
                return True, "displayed successfully"
            else:
                return True, "displayed successfully"

        elif text == "Add New Book":
            # Create add book window
            add_book_top = tk.Toplevel()
            add_book_top.title("Add New Book")
            add_book_top.geometry("400x400")

            # Create entry fields for book details
            fields = [("title", "title:"), ("author", "author:"),
                      ("copies", "copies:"), ("genre", "genre:"),
                      ("year", "year:")]
            entries = {}

            for field, label in fields:
                tk.Label(add_book_top, text=label).pack()
                entry = tk.Entry(add_book_top, font=("Arial", 20), width=20)
                entry.pack(pady=5)
                entries[field] = entry

            # Add book button
            button_add = tk.Button(add_book_top, text="Add",
                                   command=lambda: self.add_book("Book",
                                                                 entries["title"].get(),
                                                                 entries["author"].get(),
                                                                 entries["copies"].get(),
                                                                 entries["genre"].get(),
                                                                 entries["year"].get(),
                                                                 add_book_top),
                                   foreground="white", background="green",
                                   justify="center", width=15)
            button_add.pack(pady=10)
            return True

        elif text == "Notifications":
            # Display notifications window
            lib_noti = pd.read_csv("notify.csv")
            if lib_noti is not None:
                window_noti = tk.Tk()
                window_noti.geometry("600x500")
                noti_root = ttk.Treeview(window_noti, columns=list(lib_noti.columns),
                                         show="headings")

                # Configure columns and populate data
                for column in lib_noti.columns:
                    noti_root.heading(column, text=column)
                    noti_root.column(column, width=80, anchor=tk.W)
                for r, row in lib_noti.iterrows():
                    noti_root.insert('', 'end', values=row.tolist())

                noti_root.pack(fill=tk.BOTH, expand=True)
                noti_root.bind("<<TreeviewSelect>>",
                               lambda event: self.select_noti(event, noti_root, window_noti))
                return True

        elif text == "View Books":
            # Create book viewing window with category buttons
            view_root = tk.Tk()
            view_root.geometry("500x500")
            buttons_per_row = 4

            # Define book categories
            categories = ["All Books", "Available books", "Borrowed books",
                          "Fiction", "Classic", "Romance", "Dystopian",
                          "Psychological Drama", "Philosophy", "Epic Poetry",
                          "Gothic Fiction", "Gothic Romance", "Historical Fiction",
                          "Satire", "Science Fiction", "Adventure", "Tragedy",
                          "Fantasy", "Other geners"]

            # Create grid of category buttons
            for i, text in enumerate(categories):
                button = tk.Button(view_root, text=text,
                                   command=lambda t=text: self.factory_view_book(t),
                                   bg="#FFC0CB", width=15, height=5)
                row = i // buttons_per_row
                col = i % buttons_per_row
                button.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")

            # Configure grid columns
            for k in range(buttons_per_row):
                root.grid_columnconfigure(k, weight=1)
            return True

    def add_book(self, type, title, author, copies, genre, year, frame):
        """
        Adds a new book to the library system.

        Args:
            type: Type of library object to create
            title: Book title
            author: Book author
            copies: Number of copies
            genre: Book genre
            year: Publication year
            frame: Frame to destroy after successful addition
        """
        Library_object_factory.library_factory(self.__lib, type, title, author,
                                               copies, genre, year)
        book_data_arr = [title, author, copies, genre, year]
        f = Book.add_book(self.__lib, book_data_arr)
        if f:
            frame.destroy()

    def select_noti(self, event, frame, root):
        """
        Handles notification selection from the notification list.

        Args:
            event: Selection event
            frame: Frame containing notifications
            root: Root window
        """
        selected_noti = frame.selection()
        if selected_noti:
            id_row = selected_noti[0]
            data_row = frame.item(id_row)["values"]
            self.noti_done(data_row, frame, root)

    def noti_done(self, selected_noti_arr, frame, root):
        """
        Creates notification completion window.

        Args:
            selected_noti_arr: Selected notification data
            frame: Current frame
            root: Root window
        """
        select_w = tk.Toplevel()
        select_w.geometry("50x50")
        tk.Button(select_w, text="Notify the user",
                  command=lambda: self.delete_noti(frame, selected_noti_arr, select_w, root),
                  bg="#FFC0CB").pack(pady=10)

    def delete_noti(self, frame, selected_noti_arr, select_w, root):
        """
        Handles notification deletion after completion.

        Args:
            frame: Current frame
            selected_noti_arr: Selected notification data
            select_w: Selection window
            root: Root window
        """
        f = Notify.notify_done(self.__lib, selected_noti_arr)
        if f:
            frame.destroy()
            root.destroy()
        select_w.destroy()

    def select_book(self, event, frame, root):
        """
        Handles book selection from any book list view.

        Args:
            event: Selection event
            frame: Frame containing book list
            root: Root window
        """
        selected_book = frame.selection()
        if selected_book:
            id_row = selected_book[0]
            data_row = frame.item(id_row)["values"]
            self.select_window(data_row, frame, root)

    def select_window(self, selected_book_arr, frame, root):
        """
        Creates window with options for selected book.

        Args:
            selected_book_arr: Selected book data
            frame: Current frame
            root: Root window
        """
        select_w = tk.Toplevel()
        select_w.title("select options")
        select_w.geometry("400x150")

        # Create action buttons
        actions = ["Remove Book", "Lend Book", "Return Book", "Add Book"]
        for text in actions:
            button = tk.Button(select_w, text=text,
                               command=lambda t=text: self.factory_selected_book(frame, t,
                                                                                 selected_book_arr,
                                                                                 select_w, root),
                               bg="#FFC0CB", width=12, height=5)
            button.pack(pady=3, padx=3, side="left")


    def factory_selected_book(self, frame, text, selected_book_arr, select_w, root):
        """
        Handles different actions for selected books (Remove, Add, Lend, Return).

        Args:
            frame: Current frame
            text: Action to perform
            selected_book_arr: Selected book data
            select_w: Selection window
            root: Root window
        """
        if text == "Remove Book":
            f = Book.remove_book(self.__lib, selected_book_arr)
            if f:
                frame.destroy()
                root.destroy()
            select_w.destroy()
        elif text == "Add Book":
            f = Book.add_exist_book(self.__lib, selected_book_arr)
            if f:
                frame.destroy()
                root.destroy()
            select_w.destroy()
        elif text == "Lend Book":
            f = Book.borrow_book(self.__lib, selected_book_arr)
            if f:
                frame.destroy()
                root.destroy()
            else:
                frame.destroy()
                root.destroy()
                self.add_user_waiting_list(selected_book_arr)
            select_w.destroy()
        elif text == "Return Book":
            f = Book.return_book(self.__lib, selected_book_arr)
            if f:
                frame.destroy()
                root.destroy()
            select_w.destroy()

    def add_user_waiting_list(self, book_data_arr):
        """
        Creates a window to add a user to the waiting list for a book.

        Args:
            book_data_arr: Book data for which to add user to waiting list
        """
        # Create waiting list window
        add_user_root = tk.Tk()
        add_user_root.geometry("400x300")
        add_user_root.title("Add User To Waiting List")

        # Create main frame
        add_window = tk.Frame(add_user_root, bg="#FFC0CB", width=700, height=700)
        add_window.place(relx=0.5, rely=0.5, anchor="center")

        # Create registration frame
        register_frame = tk.Frame(add_window, bd=2, relief="solid", padx=100, pady=50, bg="#FFC0CB")
        register_frame.place(relx=0.5, rely=0.5, anchor="center")

        # Add user information entry fields
        username_label = tk.Label(register_frame, text="User name:")
        username_label.pack()
        entry_user_name = tk.Entry(register_frame, font=("Arial", 20), width=20)
        entry_user_name.pack(pady=5)

        password_label = tk.Label(register_frame, text="User Phone Number:")
        password_label.pack()
        entry_user_password = tk.Entry(register_frame, font=("Arial", 20), width=20)
        entry_user_password.pack(pady=5)

        # Add save button
        button_save = tk.Button(register_frame, text="Save",
                                command=lambda: self.user_waiting_list(entry_user_name.get(),
                                                                       entry_user_password.get(),
                                                                       book_data_arr,
                                                                       add_user_root),
                                foreground="white", background="green",
                                justify="center", width=15)
        button_save.pack(pady=10)

    def user_waiting_list(self, user_name, user_password, book_data_arr, root):
        """
        Adds a user to the waiting list for a specific book.

        Args:
            user_name: Name of user to add
            user_password: User's phone number
            book_data_arr: Book data for waiting list
            root: Window to destroy after adding user
        """
        Book.user_to_list(self.__lib, user_name, user_password, book_data_arr)
        root.destroy()

    @log_message
    def factory_view_book(self, view_type):
        """
        Handles different book viewing options based on categories or status.
        Displays books in a treeview based on selected filter.

        Args:
            view_type: Type of view/filter to apply

        Returns:
            tuple: (bool, str) Success status and message
        """
        v_book = pd.read_csv("books.csv")
        if v_book is not None:
            # Create view window
            view_book_root = tk.Tk()
            view_book_root.geometry("500x500")
            v_b_frame = ttk.Treeview(view_book_root, columns=list(v_book.columns),
                                     show="headings")

            # Configure columns
            for column in v_book.columns:
                v_b_frame.heading(column, text=column)
                v_b_frame.column(column, width=80, anchor=tk.W)

            # Handle different view types
            if view_type == "All Books":
                for r, row in v_book.iterrows():
                    v_b_frame.insert('', 'end', values=row.tolist())
                v_b_frame.pack(fill=tk.BOTH, expand=True)
                v_b_frame.bind("<<TreeviewSelect>>",
                               lambda event: self.select_book(event, v_b_frame, view_book_root))
                return True, "Displayed all books successfully"

            elif view_type == "Available books":
                valible = Book.search_book(self.__lib, "is_loaned", "No")
                for r, row in valible.iterrows():
                    v_b_frame.insert('', 'end', values=row.tolist())
                v_b_frame.pack(fill=tk.BOTH, expand=True)
                v_b_frame.bind("<<TreeviewSelect>>",
                               lambda event: self.select_book(event, v_b_frame, view_book_root))
                return True, "Displayed available books successfully"

            elif view_type == "Borrowed books":
                for r, row in v_book.iterrows():
                    if not int(row['num_of_loaned']) == 0:
                        v_b_frame.insert('', 'end', values=row.tolist())
                v_b_frame.pack(fill=tk.BOTH, expand=True)
                v_b_frame.bind("<<TreeviewSelect>>",
                               lambda event: self.select_book(event, v_b_frame, view_book_root))
                return True, "Displayed borrowed books successfully"

            # Handle genre-specific views
            elif view_type in ["Fiction", "Classic", "Romance", "Dystopian",
                               "Psychological Drama", "Philosophy", "Epic Poetry",
                               "Gothic Fiction", "Gothic Romance", "Historical Fiction",
                               "Satire", "Science Fiction", "Adventure", "Tragedy",
                               "Fantasy"]:
                for r, row in v_book.iterrows():
                    if str(row['genre']) == view_type:
                        v_b_frame.insert('', 'end', values=row.tolist())
                v_b_frame.pack(fill=tk.BOTH, expand=True)
                v_b_frame.bind("<<TreeviewSelect>>",
                               lambda event: self.select_book(event, v_b_frame, view_book_root))
                return True, "Displayed book by category successfully"

            elif view_type == "Other geners":
                main_genres = ["Fantasy", "Tragedy", "Adventure", "Science Fiction",
                               "Satire", "Historical Fiction", "Gothic Romance",
                               "Gothic Fiction", "Epic Poetry", "Philosophy",
                               "Psychological Drama", "Dystopian", "Romance",
                               "Classic", "Fiction"]
                for r, row in v_book.iterrows():
                    if str(row['genre']) not in main_genres:
                        v_b_frame.insert('', 'end', values=row.tolist())
                v_b_frame.pack(fill=tk.BOTH, expand=True)
                v_b_frame.bind("<<TreeviewSelect>>",
                               lambda event: self.select_book(event, v_b_frame, view_book_root))
                return True, "Displayed book by category successfully"
        else:
            # Handle cases where no books are found
            if view_type == "All Books":
                return True, "Displayed all books fail"
            if view_type == "Available books":
                return True, "Displayed available books fail"
            if view_type == "Borrowed books":
                return True, "Displayed borrowed books fail"
            else:
                return True, "Displayed book by category successfully"

    @log_message
    def register(self, root, frame, lib_name, password):
        """
        Handles librarian registration process.

        Args:
            root: Main window
            frame: Current frame
            lib_name: Librarian username
            password: Librarian password

        Returns:
            tuple: (bool, str) Success status and message
        """
        try:
            Library.register_librarian(self.__lib, lib_name, password)
            self.back(root, frame, "entry_window")
            return True, "registered successfully"
        except:
            return False, "registered fail"

    @log_message
    def exit_faction(self, root):
        """
        Handles logout process.

        Args:
            root: Main window

        Returns:
            tuple: (bool, str, result) Success status, message, and back operation result
        """
        try:
            return True, "log out successful", self.back(root, root, "GUI_start")
        except:
            return False, "log out failed"

    def back(self, root, frame, back_funk):
        """
        Handles navigation back to previous windows.

        Args:
            root: Main window
            frame: Current frame to destroy
            back_funk: Function to call after destroying frame

        Returns:
            bool: Success status for certain operations
        """
        frame.destroy()
        if back_funk == "entry_window":
            self.entry_window(root)
            return True
        elif back_funk == "GUI_start":
            self.GUI_start()
        elif back_funk == "main_desktop":
            self.main_desktop(root, frame)