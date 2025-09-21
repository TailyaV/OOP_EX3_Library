from Library import *
import pandas as pd

"""
A class to handle notifications for users about books they are waiting for.
"""

class Notify:
    """
    Initializes the Notify object and writes the notification details to a CSV file.
    Parameters:
    - name (str): The name of the user.
    - phone (int): The user's phone number.
    - book (str): The title of the book related to the notification.
    - massage (str): The notification message for the user.
    """
    def __init__(self, name, phone,book, massage):
            self.name = name
            self.phone = phone
            self.book = book
            self.massage = massage
            self.write_noti()

    """
    Appends a new notification to the 'notify.csv' file.
    """
    def write_noti(self):
        user_file = open("notify.csv", mode="a", newline='') # Opens the file in append mode.
        writer = csv.writer(user_file)
        user_details = [self.name, self.phone, self.book, self.massage]
        writer.writerow(user_details)  # Writes the user's notification details to the CSV.
        user_file.close()

    """
    Marks a notification as completed and updates the CSV files accordingly.
    Parameters:
    - selected_noti_arr (list): The details of the notification to be marked as completed.
    Returns:
    - bool: True if the operation is successful, False otherwise.
    """
    def notify_done(self, selected_noti_arr):
        try:
            notify = pd.read_csv("notify.csv") # Reads the 'notify.csv' file into a DataFrame.
            books = pd.read_csv("books.csv") # Reads the 'books.csv' file into a DataFrame.
            # Checks if the selected notification matches an existing notification in the CSV.
            if len(selected_noti_arr) == len(notify.columns):
                for i, row in notify.iterrows():
                    if str(row['name']) == str(selected_noti_arr[0]) and int(row['phone']) == int(selected_noti_arr[1]) and str(row['book']) == str(selected_noti_arr[2]) and str(row['massage']) == str(selected_noti_arr[3]):
                        j = i
                        notify.drop(j, inplace=True) # Deletes the matching notification from the DataFrame.
                        notify.to_csv("notify.csv", index=False) # Updates the 'notify.csv' file.
                        # Updates the waiting list for the related book in 'books.csv'.
                        for k, row in books.iterrows():
                            if str(row['title']) == str(selected_noti_arr[2]):
                                if not row["waiting_list"] == "-":
                                    num = row['waiting_list'].split(',')
                                    for l, user in enumerate(num):
                                        user_details = user.split(":")
                                        if user_details[0] == selected_noti_arr[0] and int(user_details[1]) == int(selected_noti_arr[1]) and user_details[2] == "N":
                                            num[l] = user + ":S" # Marks the notification as finalized in the waiting list.
                                            row["waiting_list"] = ','.join(num)
                                            books.loc[k, 'waiting_list'] = ','.join(num)
                                        books.to_csv("books.csv", index=False) # Updates the 'books.csv' file.
                                return True
                return False
        except FileNotFoundError:
            print("CSV not found") # Error handling for missing files
        except Exception as e:
            print(e) # Generic error handling.


