import json
import os
from .book import Book
from .member import Member


BOOKS_FILE = "data/books.json"
MEMBERS_FILE = "data/members.json"


class Library:
    def __init__(self):
        self.books = {}
        self.members = {}
        self.load_data()

    def add_book(self, book):
        self.books[book.isbn] = book

    def register_member(self, member):
        self.members[member.member_id] = member

    def borrow_book(self, member_id, isbn):
        if member_id not in self.members:
            return "Member not found."

        if isbn not in self.books:
            return "Book not found."

        book = self.books[isbn]
        member = self.members[member_id]

        success, msg = book.check_out(member_id)
        if not success:
            return msg

        member.borrow_book(isbn)
        return msg

    def return_book(self, member_id, isbn):
        if member_id not in self.members or isbn not in self.books:
            return "Invalid member or book."

        book = self.books[isbn]
        member = self.members[member_id]

        book.return_book()
        member.return_book(isbn)
        return "Book returned."

    def search_book(self, keyword):
        results = []
        for book in self.books.values():
            if keyword.lower() in book.title.lower():
                results.append(book)
        return results

    def save_data(self):
        with open(BOOKS_FILE, "w") as f:
            json.dump({isbn: book.to_dict() for isbn, book in self.books.items()}, f, indent=4)

        with open(MEMBERS_FILE, "w") as f:
            json.dump({mid: member.to_dict() for mid, member in self.members.items()}, f, indent=4)

    def load_data(self):
        if os.path.exists(BOOKS_FILE):
            with open(BOOKS_FILE, "r") as f:
                data = json.load(f)
                for isbn, book_data in data.items():
                    self.books[isbn] = Book.from_dict(book_data)

        if os.path.exists(MEMBERS_FILE):
            with open(MEMBERS_FILE, "r") as f:
                data = json.load(f)
                for mid, member_data in data.items():
                    self.members[mid] = Member.from_dict(member_data)