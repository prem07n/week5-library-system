from .library import Library
from .book import Book
from .member import Member


def main():
    library = Library()

    while True:
        print("\nLIBRARY MANAGEMENT SYSTEM")
        print("1. Add Book")
        print("2. Register Member")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Search Book")
        print("6. Save & Exit")
        print("0. Exit Without Saving")

        choice = input("Enter choice: ")

        if choice == "1":
            title = input("Title: ")
            author = input("Author: ")
            isbn = input("ISBN: ")
            book = Book(title, author, isbn)
            library.add_book(book)
            print("Book added.")

        elif choice == "2":
            name = input("Name: ")
            member_id = input("Member ID: ")
            member = Member(name, member_id)
            library.register_member(member)
            print("Member registered.")

        elif choice == "3":
            member_id = input("Member ID: ")
            isbn = input("ISBN: ")
            print(library.borrow_book(member_id, isbn))

        elif choice == "4":
            member_id = input("Member ID: ")
            isbn = input("ISBN: ")
            print(library.return_book(member_id, isbn))

        elif choice == "5":
            keyword = input("Enter title keyword: ")
            results = library.search_book(keyword)
            for book in results:
                print(book)

        elif choice == "6":
            library.save_data()
            print("Data saved.")
            break

        elif choice == "0":
            break


if __name__ == "__main__":
    main()