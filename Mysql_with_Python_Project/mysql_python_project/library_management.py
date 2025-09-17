'''Python script to:
Add new books.
Borrow a book (set available = FALSE).
Return a book (set available = TRUE).
Show all available books.'''
import mysql.connector
try:
    conn = mysql.connector.connect(
        host = 'localhost',
        user = "root",
        password = "Yelloju@2001",
        database = "learners"
    )
    cursor = conn.cursor()
except mysql.connector.Error as err:
    print(f"connection error: {err}")
    exit(1)

def add_new_books(title,author,available):
    try:
        query = " insert into books(title,author,available) values(%s,%s,%s)"
        values = (title, author, available)
        cursor.execute(query,values)
        conn.commit()
        print(f'book {title} added!')
    except mysql.connector.Error as err:
        print(f"insert error : {err}")

''''add_new_books("Atomic habits", " new capt", True)
add_new_books("deep work","xyz",True)
add_new_books("emotional intelligence", "abc", True)'''
print("\ncurrent books: ")

def borrow_book (title):
    try:
        query = "update books set available = false where title =%s and available = True"
        cursor.execute(query,(title,))
        if cursor.rowcount > 0:
            conn.commit()
            print(f"book {title} borrowed!")
        else:
            print(f"book {title} is not available or doesnt exist")
    except mysql.connector.Error as err:
        print(f" borrow_error: {err}")
def return_book(title):
    try:
        query = "update books set available = True where title = %s and available = False "
        cursor.execute(query,(title,))
        if cursor.rowcount > 0:
            conn.commit()
            print(f"book{title} is returned!")
        else:
            print(f"book {title} doesnt exit or borrowed")
    except mysql.connector.Error as err:
        print(f"return_error: {err}")

def show_available_books():
    try:
        query = "select id, title, author from books where available = True"
        cursor.execute(query)
        books = cursor.fetchall()
        if books:
            print("\nAvailable Books:")
            for book in books:
                print(f"ID: {book[0]}, Title: {book[1]}, Author: {book[2]}")
        else:
            print("No books available.")
    except mysql.connector.Error as err:
        print(f"available_error: {err}")




def menu():
    while True:
        print("\n--- library menu ---")
        print("1.add books")
        print("2.borrow books")
        print("3.return books")
        print("4.show available books")
        print("5. exit")

        choose = input("enter your choice(1-5):  ")

        if choose =="1":
            title = input ("enter the title :  ")
            author = input ("enter the author : ")
            available = int(input("enter 0 for false or 1 true: "))
            add_new_books(title, author,available)

        elif choose == "2":
            title = input("enter the title of borrowing book:  ")
            borrow_book(title)

        elif choose == "3":
            title = input("entern the return book title :  ")
            return_book(title)
        
        elif choose == "4":
            
            show_available_books()

        elif choose == "5":
            print("goodbye!")
            cursor.close