# Library Management System

A comprehensive Python-based Library Management System that provides an intuitive interface for managing books, members, and borrowing operations in a library setting.

# 📋 Table of Contents
Overview

Features

Installation

Usage

Project Structure

API Documentation

Testing

Contributing

License

# 🏗️ Overview
This project implements a complete library management solution with a robust backend system (LibrarySystem class), an interactive command-line interface, and comprehensive unit tests. The system handles all core library operations including book inventory management, member registration, and borrowing/returning processes with proper validation and error handling.

# ✨ Features
📖 Book Management
Add Books with unique ISBN validation

Search Books by title or author with case-insensitive matching

List All Books with detailed availability status

Update Book details (title, author, genre, copies)

Delete Books with borrowed copy protection

👥 Member Management
Add Members with unique email validation and auto-generated IDs

List All Members with borrowed book counts

Update Member information (name, email)

Delete Members (only if no borrowed books)

🔄 Borrowing System
Borrow Books with constraints (max 3 books per member)

Return Books with automatic availability updates

Real-time Availability tracking

Borrowing Limit enforcement

Duplicate Borrowing prevention

🛡️ Validation & Safety
Genre Validation (Fiction, Non-Fiction, Mystery, Romance, Sci-Fi, Biography)

Duplicate Prevention for ISBN and member emails

Data Integrity checks before deletions

Input Validation throughout the system

Error Handling with meaningful messages

# 🚀 Installation
# Prerequisites
Python 3.6 or higher

# Setup
Clone the repository:

# bash
git clone <repository-url>
cd library-management-system
Ensure all project files are in the same directory:

operations.py - Core library system class

main.py - Interactive menu interface

test.py - Unit tests

demo.py - Demonstration script

# 💻 Usage
Running the Interactive System
bash
python main.py
Running Tests
bash
python test.py
Running Demo
bash
python demo.py


# 🗂️ Project Structure
text
library-management-system/
├── operations.py          # Core LibrarySystem class with all business logic
├── main.py               # Interactive menu-driven interface
├── test.py               # Comprehensive unit test suite
├── demo.py               # Demonstration script with sample operations
└── README.md             # Project documentation


# 📚 API Documentation
Core LibrarySystem Class
Book Operations
python
add_book(isbn, title, author, genre, total_copies)
search_books(search_term)
list_books()
update_book(isbn, **kwargs)
delete_book(isbn)
Member Operations
python
add_member(name, email)
list_members()
update_member(member_id, **kwargs)
delete_member(member_id)
Borrowing Operations
python
borrow_book(member_id, isbn)
return_book(member_id, isbn)
Example Usage
python
from operations import LibrarySystem


# Initialize the system
library = LibrarySystem()

# Add a book
library.add_book("978-1", "The Great Gatsby", "F. Scott Fitzgerald", "Fiction", 5)

# Add a member
library.add_member("Alice Johnson", "alice@email.com")

# Borrow a book
library.borrow_book(1, "978-1")

# Return a book
library.return_book(1, "978-1")


# 🧪 Testing
The project includes comprehensive unit tests covering:

✅ Book addition and validation

✅ Member registration and management

✅ Borrowing and returning operations

✅ Error handling and edge cases

✅ Data integrity checks

✅ Search functionality

Run the test suite to verify all functionality:
bash
python test.py


# 🎯 Key Features in Action

Data Validation
Prevents adding books with duplicate ISBNs

Ensures books use valid genre categories

Validates member email uniqueness


Safety Features
Prevents deletion of borrowed books

Blocks member deletion with active borrows

Enforces maximum borrowing limits (3 books per member)


Real-time Updates
Automatic availability tracking

Instant search results

Live member borrowing status


# 🤝 Contributing
Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

# Development Setup
Fork the repository

Create a feature branch

Make your changes

Add tests for new functionality

Ensure all tests pass

Submit a pull request


# 📄 License
This project is open source and available under the MIT License.

Built with Python • Comprehensive Testing • User-Friendly Interface • Robust Error Handling

# For questions or support, please open an issue in the repository.

