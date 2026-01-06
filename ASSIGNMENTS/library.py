import csv
import os

FILENAME = "library.csv"


if not os.path.exists(FILENAME):
    with open(FILENAME, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["title", "author", "status"])  


def read_books():
    with open(FILENAME, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_books(books):
    with open(FILENAME, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["title", "author", "status"])
        writer.writeheader()
        writer.writerows(books)


def list_books():
    books = read_books()
    if not books:
        print("No books in library.")
        return
    print("\n=== Library Books ===")
    for i, b in enumerate(books, 1):
        print(f"{i}. {b['title']} by {b['author']} [{b['status']}]")

def add_book():
    title  = input("Book title: ")
    author = input("Author: ")
    books = read_books()
    books.append({"title": title, "author": author, "status": "available"})
    write_books(books)
    print("Book added.")

def remove_book():
    list_books()
    books = read_books()
    num = input("Enter number of book to remove: ")
    if num.isdigit() and 1 <= int(num) <= len(books):
        books.pop(int(num)-1)
        write_books(books)
        print("Book removed.")
    else:
        print("Invalid selection.")

def borrow_return(book_action):
    list_books()
    books = read_books()
    num = input(f"Enter number of book to {book_action}: ")
    if num.isdigit() and 1 <= int(num) <= len(books):
        book = books[int(num)-1]
        if book_action == "borrow":
            if book["status"] == "available":
                book["status"] = "borrowed"
                print("Book borrowed.")
            else:
                print("Already borrowed.")
        else:  # return
            if book["status"] == "borrowed":
                book["status"] = "available"
                print("Book returned.")
            else:
                print("That book wasn’t borrowed.")
        write_books(books)
    else:
        print("Invalid selection.")


# --- Menu loop ---
while True:
    print("\n=== Library Management System ===")
    print("1. List books")
    print("2. Add book")
    print("3. Remove book")
    print("4. Borrow book")
    print("5. Return book")
    print("6. Exit")

    choice = input("Choose (1-6): ")

    if   choice == "1": list_books()
    elif choice == "2": add_book()
    elif choice == "3": remove_book()
    elif choice == "4": borrow_return("borrow")
    elif choice == "5": borrow_return("return")
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
