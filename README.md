# Library Management System

## Project Description

The Library Management System is a command-line based Python application developed using Object-Oriented Programming principles. The system allows librarians to manage books, register members, and handle borrowing and return operations efficiently.

This project demonstrates practical implementation of classes, objects, file handling, and modular design to simulate a real-world library environment.

---

## Objectives

The main objective of this project is to:

- Apply Object-Oriented Programming concepts in a real-world scenario
- Design interacting classes such as Book, Member, and Library
- Implement borrowing and return logic with due date tracking
- Store and retrieve data using JSON files
- Build a structured and maintainable project architecture

---

## Features

- Add new books to the library
- Register new members
- Borrow books with automatic due date assignment
- Return books and update availability
- Search books by title keyword
- Save and load data using JSON files
- Maintain persistent records between program runs
- Organized modular structure
- Error handling for invalid inputs

---

## Class Structure

### Book Class
- Attributes: title, author, isbn, year, available, borrowed_by, due_date
- Methods:
  - check_out()
  - return_book()
  - to_dict()
  - from_dict()

### Member Class
- Attributes: name, member_id, borrowed_books, max_books
- Methods:
  - borrow_book()
  - return_book()
  - to_dict()
  - from_dict()

### Library Class
- Attributes:
  - books (dictionary)
  - members (dictionary)
- Methods:
  - add_book()
  - register_member()
  - borrow_book()
  - return_book()
  - search_book()
  - save_data()
  - load_data()

---

## Project Structure

week5-library-system/
│
├── library_system/
│   ├── __init__.py
│   ├── book.py
│   ├── member.py
│   ├── library.py
│   └── main.py
│
├── data/
│   ├── books.json
│   ├── members.json
│   └── backup/
│
├── tests/
│   ├── test_book.py
│   ├── test_member.py
│   └── test_library.py
│
├── requirements.txt
├── README.md
└── .gitignore

---

## How to Run

1. Open terminal inside the project folder.
2. Make sure Python 3 is installed.
3. Run the following command:

python -m library_system.main

---

## Data Storage

The system stores all books and member records in JSON format:

- books.json
- members.json

This ensures that data persists even after the program is closed.

---

## Testing

Basic test files are included inside the `tests` folder to verify:

- Book object creation
- Member borrowing logic
- Library borrow and return operations

All major functionalities were manually tested to ensure proper behavior.

---

## What I Learned

- Designing real-world systems using classes and objects
- Managing relationships between multiple classes
- Using dictionaries to organize structured data
- Implementing JSON-based data persistence
- Structuring a Python project using modular architecture
- Handling file errors and input validation

---

## Requirements

Python 3.x

No external libraries are required.

