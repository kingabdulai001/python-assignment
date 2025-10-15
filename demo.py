from operations import LibrarySystem

def main():
    library = LibrarySystem()
    
    print("=" * 60)
    print("LIBRARY MANAGEMENT SYSTEM DEMO")
    print("=" * 60)
    
    # Add Books
    print("\n--- ADDING BOOKS ---")
    print(library.add_book("978-1", "The Great Gatsby", "F. Scott Fitzgerald", "Fiction", 5))
    print(library.add_book("978-2", "1984", "George Orwell", "Fiction", 3))
    print(library.add_book("978-3", "Sapiens", "Yuval Noah Harari", "Non-Fiction", 4))
    print(library.add_book("978-4", "The Hobbit", "J.R.R. Tolkien", "Fiction", 2))
    
    # Try adding duplicate ISBN
    print(library.add_book("978-1", "Duplicate Book", "Author", "Fiction", 2))
    
    # Try invalid genre
    print(library.add_book("978-5", "Bad Genre", "Author", "InvalidGenre", 2))
    
    # List all books
    print("\n--- ALL BOOKS ---")
    for book in library.list_books():
        print(f"ISBN: {book['ISBN']}, Title: {book['title']}, Author: {book['author']}, "
              f"Genre: {book['genre']}, Available: {book['available_copies']}/{book['total_copies']}")
    
    # Search books
    print("\n--- SEARCHING BOOKS (search: 'Orwell') ---")
    results = library.search_books("Orwell")
    if isinstance(results, list):
        for book in results:
            print(f"Found: {book['title']} by {book['author']}")
    else:
        print(results)
    
    # Add Members
    print("\n--- ADDING MEMBERS ---")
    print(library.add_member("Alice Johnson", "alice@email.com"))
    print(library.add_member("Bob Smith", "bob@email.com"))
    print(library.add_member("Charlie Brown", "charlie@email.com"))
    
    # Try duplicate email
    print(library.add_member("Alice Clone", "alice@email.com"))
    
    # List members
    print("\n--- ALL MEMBERS ---")
    for member in library.list_members():
        print(f"ID: {member['member_id']}, Name: {member['name']}, "
              f"Email: {member['email']}, Borrowed: {len(member['borrowed_books'])}")
    
    # Borrow books
    print("\n--- BORROWING BOOKS ---")
    print(library.borrow_book(1, "978-1"))  # Alice borrows Great Gatsby
    print(library.borrow_book(1, "978-2"))  # Alice borrows 1984
    print(library.borrow_book(2, "978-3"))  # Bob borrows Sapiens
    
    # Try borrowing same book again
    print(library.borrow_book(1, "978-1"))
    
    # Return books
    print("\n--- RETURNING BOOKS ---")
    print(library.return_book(1, "978-1"))  # Alice returns Great Gatsby
    
    # Update book
    print("\n--- UPDATING BOOK ---")
    print(library.update_book("978-2", total_copies=5, available_copies=4))
    
    # Try to delete book with borrowed copies
    print("\n--- TRYING TO DELETE BORROWED BOOK ---")
    print(library.delete_book("978-2"))  # Should fail (Alice borrowed it)
    
    # Try to delete member with borrowed books
    print("\n--- TRYING TO DELETE MEMBER WITH BORROWED BOOKS ---")
    print(library.delete_member(1))  # Should fail (Alice has borrowed book)
    
    # Return and delete
    print("\n--- RETURN BOOK AND DELETE ---")
    print(library.return_book(1, "978-2"))
    print(library.delete_member(3))  # Charlie has no books
    
    # Final status
    print("\n--- FINAL BOOK STATUS ---")
    for book in library.list_books():
        print(f"{book['title']}: {book['available_copies']}/{book['total_copies']} available")
    
    print("\n" + "=" * 60)
    print("DEMO COMPLETE!")
    print("=" * 60)

if __name__ == "__main__":
    main()
