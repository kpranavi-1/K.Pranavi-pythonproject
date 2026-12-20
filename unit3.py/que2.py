class Book:
    def __init__(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) == 13


class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []
        self.fine = 0


class Library:
    loan_days = 14

    def __init__(self):
        self.books = []
        self.members = []
        self.history = []

    @classmethod
    def set_loan_days(cls, days):
        cls.loan_days = days

    def add_book(self, book):
        self.books.append(book)

    def add_member(self, member):
        self.members.append(member)

    def search_book(self, title):
        for book in self.books:
            if title.lower() in book.title.lower():
                print(book.title, "-", book.author,
                      "| Available:", book.available)

    def issue_book(self, member, book):
        if book.available:
            if len(member.borrowed_books) < 3:
                book.available = False
                member.borrowed_books.append(book)
                self.history.append("Issued: " + book.title)
                print("Book issued successfully!")
            else:
                print("Borrowing limit reached!")
        else:
            print("Book is not available!")

    def return_book(self, member, book, days):
        if book in member.borrowed_books:
            member.borrowed_books.remove(book)
            book.available = True

            late_days = max(0, days - Library.loan_days)
            fine = late_days * 5
            member.fine += fine

            self.history.append("Returned: " + book.title)
            print("Book returned successfully!")
            print("Fine:", fine)
        else:
            print("Book was not borrowed by this member!")


library = Library()

while True:
    print("\n----- LIBRARY MANAGEMENT SYSTEM -----")
    print("1. Add Book")
    print("2. Add Member")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Show History")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        isbn = input("Enter ISBN (13 digits): ")

        if Book.validate_isbn(isbn):
            title = input("Enter Book Title: ")
            author = input("Enter Author: ")
            library.add_book(Book(isbn, title, author))
            print("Book added successfully!")
        else:
            print("Invalid ISBN!")

    elif choice == "2":
        name = input("Enter Member Name: ")
        member = Member(name)
        library.add_member(member)
        print("Member added successfully!")

    elif choice == "3":
        title = input("Enter Book Title: ")
        library.search_book(title)

    elif choice == "4":
        name = input("Enter Member Name: ")
        title = input("Enter Book Title: ")

        member = next((m for m in library.members
                       if m.name.lower() == name.lower()), None)

        book = next((b for b in library.books
                     if b.title.lower() == title.lower()), None)

        if member and book:
            library.issue_book(member, book)
        else:
            print("Member or Book not found!")

    elif choice == "5":
        name = input("Enter Member Name: ")
        title = input("Enter Book Title: ")
        days = int(input("Enter number of days borrowed: "))

        member = next((m for m in library.members
                       if m.name.lower() == name.lower()), None)

        book = next((b for b in library.books
                     if b.title.lower() == title.lower()), None)

        if member and book:
            library.return_book(member, book, days)
        else:
            print("Member or Book not found!")

    elif choice == "6":
        print("\nTransaction History:")
        for item in library.history:
            print(item)

    elif choice == "7":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")