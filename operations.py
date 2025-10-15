class LibrarySystem:
    def __init__(self):
        # Data Structures
        self.books = {}  # ISBN -> book details (dict)
        self.members = []  # List of member dictionaries
        self.genres = ("Fiction", "Non-Fiction", "Mystery", "Romance", "Sci-Fi", "Biography")
        self.next_member_id = 1
    
    # ==================== BOOK FUNCTIONS ====================
    
    def add_book(self, isbn, title, author, genre, total_copies):
        """Add a book if ISBN is unique and genre is valid"""
        if isbn in self.books:
            return f"Error: Book with ISBN {isbn} already exists!"
        
        if genre not in self.genres:
            return f"Error: Invalid genre '{genre}'. Valid genres: {self.genres}"
        
        self.books[isbn] = {
            "title": title,
            "author": author,
            "genre": genre,
            "total_copies": total_copies,
            "available_copies": total_copies
        }
        return f"Success: Book '{title}' added successfully!"
    
    def search_books(self, search_term):
        """Search books by title or author"""
        results = []
        search_term_lower = search_term.lower()
        
        for isbn, book in self.books.items():
            if (search_term_lower in book["title"].lower() or 
                search_term_lower in book["author"].lower()):
                results.append({
                    "ISBN": isbn,
                    **book
                })
        
        if results:
            return results
        return "No books found matching your search."
    
    def list_books(self):
        """List all books with their details"""
        if not self.books:
            return "No books in the library."
        
        book_list = []
        for isbn, book in self.books.items():
            book_list.append({
                "ISBN": isbn,
                **book
            })
        return book_list
    
    def update_book(self, isbn, **kwargs):
        """Update book details"""
        if isbn not in self.books:
            return f"Error: Book with ISBN {isbn} not found!"
        
        if "genre" in kwargs and kwargs["genre"] not in self.genres:
            return f"Error: Invalid genre. Valid genres: {self.genres}"
        
        for key, value in kwargs.items():
            if key in self.books[isbn]:
                self.books[isbn][key] = value
        
        return f"Success: Book with ISBN {isbn} updated!"
    
    def delete_book(self, isbn):
        """Delete book only if no borrowed items"""
        if isbn not in self.books:
            return f"Error: Book with ISBN {isbn} not found!"
        
        book = self.books[isbn]
        if book["available_copies"] < book["total_copies"]:
            return f"Error: Cannot delete book. Some copies are currently borrowed!"
        
        title = book["title"]
        del self.books[isbn]
        return f"Success: Book '{title}' deleted successfully!"
    
    # ==================== MEMBER FUNCTIONS ====================
    
    def add_member(self, name, email):
        """Add a member if ID is unique"""
        for member in self.members:
            if member["email"] == email:
                return f"Error: Member with email {email} already exists!"
        
        new_member = {
            "member_id": self.next_member_id,
            "name": name,
            "email": email,
            "borrowed_books": []
        }
        
        self.members.append(new_member)
        member_id = self.next_member_id
        self.next_member_id += 1
        
        return f"Success: Member '{name}' added with ID {member_id}!"
    
    def list_members(self):
        """List all members"""
        if not self.members:
            return "No members in the system."
        return self.members
    
    def update_member(self, member_id, **kwargs):
        """Update member details"""
        member = self._find_member(member_id)
        if not member:
            return f"Error: Member with ID {member_id} not found!"
        
        for key, value in kwargs.items():
            if key in member and key != "member_id":
                member[key] = value
        
        return f"Success: Member ID {member_id} updated!"
    
    def delete_member(self, member_id):
        """Delete member only if no borrowed books"""
        member = self._find_member(member_id)
        if not member:
            return f"Error: Member with ID {member_id} not found!"
        
        if member["borrowed_books"]:
            return f"Error: Cannot delete member. They have {len(member['borrowed_books'])} borrowed book(s)!"
        
        self.members.remove(member)
        return f"Success: Member ID {member_id} deleted!"
    
    # ==================== BORROW/RETURN FUNCTIONS ====================
    
    def borrow_book(self, member_id, isbn):
        """Member can borrow up to 3 books"""
        member = self._find_member(member_id)
        if not member:
            return f"Error: Member with ID {member_id} not found!"
        
        if isbn not in self.books:
            return f"Error: Book with ISBN {isbn} not found!"
        
        if len(member["borrowed_books"]) >= 3:
            return f"Error: Member has reached maximum borrowing limit (3 books)!"
        
        book = self.books[isbn]
        if book["available_copies"] <= 0:
            return f"Error: Book '{book['title']}' is not available!"
        
        if isbn in member["borrowed_books"]:
            return f"Error: Member has already borrowed this book!"
        
        book["available_copies"] -= 1
        member["borrowed_books"].append(isbn)
        
        return f"Success: '{book['title']}' borrowed by {member['name']}!"
    
    def return_book(self, member_id, isbn):
        """Return borrowed book"""
        member = self._find_member(member_id)
        if not member:
            return f"Error: Member with ID {member_id} not found!"
        
        if isbn not in self.books:
            return f"Error: Book with ISBN {isbn} not found!"
        
        if isbn not in member["borrowed_books"]:
            return f"Error: Member has not borrowed this book!"
        
        book = self.books[isbn]
        book["available_copies"] += 1
        member["borrowed_books"].remove(isbn)
        
        return f"Success: '{book['title']}' returned by {member['name']}!"
    
    # ==================== HELPER FUNCTIONS ====================
    
    def _find_member(self, member_id):
        """Helper function to find member by ID"""
        for member in self.members:
            if member["member_id"] == member_id:
                return member
        return None
