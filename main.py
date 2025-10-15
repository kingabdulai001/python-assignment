from operations import LibrarySystem

def display_menu():
    print("\n=== Library Management System ===")
    print("1. Add Book")
    print("2. Search Books")
    print("3. List All Books")
    print("4. Update Book")
    print("5. Delete Book")
    print("6. Add Member")
    print("7. List All Members")
    print("8. Update Member")
    print("9. Delete Member")
    print("10. Borrow Book")
    print("11. Return Book")
    print("12. Exit")
    print("================================")

def main():
    library = LibrarySystem()
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-12): ").strip()
        
        if choice == "1":
            isbn = input("Enter ISBN: ").strip()
            title = input("Enter book title: ").strip()
            author = input("Enter author name: ").strip()
            genre = input("Enter genre (Fiction/Non-Fiction/Mystery/Romance/Sci-Fi/Biography): ").strip()
            try:
                total_copies = int(input("Enter total copies: ").strip())
                print(library.add_book(isbn, title, author, genre, total_copies))
            except ValueError:
                print("Error: Total copies must be a number!")
                
        elif choice == "2":
            search_term = input("Enter search term (title or author): ").strip()
            results = library.search_books(search_term)
            if isinstance(results, list):
                for book in results:
                    print(f"ISBN: {book['ISBN']}, Title: {book['title']}, Author: {book['author']}, "
                          f"Genre: {book['genre']}, Available: {book['available_copies']}/{book['total_copies']}")
            else:
                print(results)
                
        elif choice == "3":
            results = library.list_books()
            if isinstance(results, list):
                for book in results:
                    print(f"ISBN: {book['ISBN']}, Title: {book['title']}, Author: {book['author']}, "
                          f"Genre: {book['genre']}, Available: {book['available_copies']}/{book['total_copies']}")
            else:
                print(results)
                
        elif choice == "4":
            isbn = input("Enter ISBN of book to update: ").strip()
            print("Enter new values (leave blank to keep unchanged):")
            title = input("New title: ").strip()
            author = input("New author: ").strip()
            genre = input("New genre: ").strip()
            total_copies = input("New total copies: ").strip()
            
            kwargs = {}
            if title:
                kwargs["title"] = title
            if author:
                kwargs["author"] = author
            if genre:
                kwargs["genre"] = genre
            if total_copies:
                try:
                    kwargs["total_copies"] = int(total_copies)
                    kwargs["available_copies"] = int(total_copies)  # Assume new copies are available
                except ValueError:
                    print("Error: Total copies must be a number!")
                    continue
            if kwargs:
                print(library.update_book(isbn, **kwargs))
            else:
                print("No updates provided!")
                
        elif choice == "5":
            isbn = input("Enter ISBN of book to delete: ").strip()
            print(library.delete_book(isbn))
            
        elif choice == "6":
            name = input("Enter member name: ").strip()
            email = input("Enter member email: ").strip()
            print(library.add_member(name, email))
            
        elif choice == "7":
            results = library.list_members()
            if isinstance(results, list):
                for member in results:
                    print(f"ID: {member['member_id']}, Name: {member['name']}, "
                          f"Email: {member['email']}, Borrowed: {len(member['borrowed_books'])}")
            else:
                print(results)
                
        elif choice == "8":
            try:
                member_id = int(input("Enter member ID to update: ").strip())
                print("Enter new values (leave blank to keep unchanged):")
                name = input("New name: ").strip()
                email = input("New email: ").strip()
                
                kwargs = {}
                if name:
                    kwargs["name"] = name
                if email:
                    kwargs["email"] = email
                if kwargs:
                    print(library.update_member(member_id, **kwargs))
                else:
                    print("No updates provided!")
            except ValueError:
                print("Error: Member ID must be a number!")
                
        elif choice == "9":
            try:
                member_id = int(input("Enter member ID to delete: ").strip())
                print(library.delete_member(member_id))
            except ValueError:
                print("Error: Member ID must be a number!")
                
        elif choice == "10":
            try:
                member_id = int(input("Enter member ID: ").strip())
                isbn = input("Enter ISBN of book to borrow: ").strip()
                print(library.borrow_book(member_id, isbn))
            except ValueError:
                print("Error: Member ID must be a number!")
                
        elif choice == "11":
            try:
                member_id = int(input("Enter member ID: ").strip())
                isbn = input("Enter ISBN of book to return: ").strip()
                print(library.return_book(member_id, isbn))
            except ValueError:
                print("Error: Member ID must be a number!")
                
        elif choice == "12":
            print("Exiting Library Management System. Goodbye!")
            break
            
        else:
            print("Invalid choice! Please select a number between 1 and 12.")

if __name__ == "__main__":
    main()
