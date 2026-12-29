#main library

from menu import menu
from library_add import addbook
from deletebook import deletebook
from library_update import updatebook
from library_view_book_details import view_book_alldetails,view_book_details
from library_search import searchbook
from library_issue import issuebook,view_issued_books
from library_return import returnbook
from database_setup import setup_database
setup_database()
while(1):
    menu()
    try:
        ch=int(input("Enter your choice: "))
        match(ch):
            case 1: addbook()
            case 2:deletebook()
            case 3:updatebook()
            case 4:
                view_book_details()
            case 5:view_book_alldetails()
            case 6:searchbook()
            case 7:issuebook()
            case 8:returnbook()
            case 9:view_issued_books()
            case 10:
                print("thank you for using this program")
                break
            case _:
                print("please enter a valid choice-----try again")
    except ValueError:
        print("Please enter a valid choice")

