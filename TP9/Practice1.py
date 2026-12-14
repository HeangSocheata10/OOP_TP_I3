
# Practice 1: Library Management System

class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_available = True


class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id


class Library:
    def __init__(self):
        self.books = []
        self.members = []

    # Add a book
    def add_book(self, book):
        self.books.append(book)

    # Add a member
    def add_member(self, member):
        self.members.append(member)

    # Borrow a book
    def borrow_book(self, member_id, isbn):
        for member in self.members:
            if member.member_id == member_id:

                for book in self.books:
                    if book.isbn == isbn:

                        if book.is_available:
                            book.is_available = False
                            print("Book borrowed successfully.")
                        else:
                            print("Book is already borrowed.")

                        return

                print("Book not found!")
                return

        print("Member not found!")

    # Return a book
    def return_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:

                if not book.is_available:
                    book.is_available = True
                    print("Book returned successfully.")
                else:
                    print("Book is already available.")

                return

        print("Book not found!")

    # Display available books
    def display_available_books(self):
        print("\n----- AVAILABLE BOOKS -----")

        for book in self.books:
            if book.is_available:
                print("Title:", book.title)
                print("Author:", book.author)
                print("ISBN:", book.isbn)
                print("------------------------")


# Create Book objects
b1 = Book("Python Basics", "Menghean", "B001")
b2 = Book("Data Science", "Makara", "B002")
b3 = Book("Machine Learning", "Sivchheong", "B003")

# Create Member objects
m1 = Member("Cheata", "M001")
m2 = Member("Fish", "M002")

# Create Library object
library = Library()

# Add books
library.add_book(b1)
library.add_book(b2)
library.add_book(b3)

# Add members
library.add_member(m1)
library.add_member(m2)

# Display available books
library.display_available_books()

# Borrow a book
library.borrow_book("M001", "B001")

# Display available books after borrowing
library.display_available_books()

# Return a book
library.return_book("B001")

# Display available books after returning
library.display_available_books()




