"""
Simple Library Program
Author: Zack
Date: October 2025
Version: 1.0
Purpose: Support borrowing and returning of books using a menu-driven interface.
"""

# Initialize book lists
available_books = [
    "The Maze Runner",
    "Percy Jackson: Sea of Monsters",
    "Wonder",
    "Diary of a Wimpy Kid",
    "Charlotte's Web"
]
borrowed_books = []

# Function to display available and borrowed books
def display_books():
    print("\nAvailable Books:")
    if available_books:
        for i, book in enumerate(available_books, start=1):
            print(f"{i}. {book}")
    else:
        print("No available books.")

    print("\nBorrowed Books:")
    if borrowed_books:
        for i, book in enumerate(borrowed_books, start=1):
            print(f"{i}. {book}")
    else:
        print("No borrowed books.")
    print()

# Function to borrow a book
def borrow_book():
    if not available_books:
        print("No books available to borrow.\n")
        return

    print("\nAvailable books:")
    for i, book in enumerate(available_books, start=1):
        print(f"{i}. {book}")
    try:
        choice = int(input("Enter the book number that you want to borrow: "))
        if 1 <= choice <= len(available_books):
            selected_book = available_books.pop(choice - 1)
            borrowed_books.append(selected_book)
            print(f'Thank you, you have borrowed "{selected_book}".\n')
        else:
            print("Invalid book number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

# Function to return a book
def return_book():
    if not borrowed_books:
        print("No books to return.\n")
        return

    print("\nBorrowed books:")
    for i, book in enumerate(borrowed_books, start=1):
        print(f"{i}. {book}")
    try:
        choice = int(input("Enter the book number that you want to return: "))
        if 1 <= choice <= len(borrowed_books):
            returned_book = borrowed_books.pop(choice - 1)
            available_books.append(returned_book)
            print(f'Thank you, you have returned "{returned_book}".\n')
        else:
            print("Invalid book number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

# Main loop
def main():
    while True:
        print("Welcome to the library. Please use the following menu to enter your choice.")
        print("1. Display available and borrowed books")
        print("2. Borrow a book")
        print("3. Return a book")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            display_books()
        elif choice == "2":
            borrow_book()
        elif choice == "3":
            return_book()
        elif choice == "4":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.\n")

# Run the program
main()
