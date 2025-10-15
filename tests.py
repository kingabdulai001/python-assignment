import unittest
from operations import LibrarySystem

class TestLibrarySystem(unittest.TestCase):
    def setUp(self):
        self.library = LibrarySystem()
        self.library.add_book("978-1", "The Great Gatsby", "F. Scott Fitzgerald", "Fiction", 5)
        self.library.add_member("Alice Johnson", "alice@email.com")

    def test_add_book_success(self):
        result = self.library.add_book("978-2", "1984", "George Orwell", "Fiction", 3)
        self.assertEqual(result, "Success: Book '1984' added successfully!")
        self.assertIn("978-2", self.library.books)

    def test_add_book_duplicate_isbn(self):
        result = self.library.add_book("978-1", "Duplicate Book", "Author", "Fiction", 2)
        self.assertEqual(result, "Error: Book with ISBN 978-1 already exists!")

    def test_add_book_invalid_genre(self):
        result = self.library.add_book("978-3", "Bad Genre", "Author", "InvalidGenre", 2)
        self.assertEqual(result, f"Error: Invalid genre 'InvalidGenre'. Valid genres: {self.library.genres}")

    def test_search_books_by_author(self):
        results = self.library.search_books("Fitzgerald")
        self.assertIsInstance(results, list)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["title"], "The Great Gatsby")

    def test_search_books_no_results(self):
        result = self.library.search_books("Nonexistent")
        self.assertEqual(result, "No books found matching your search.")

    def test_add_member_success(self):
        result = self.library.add_member("Bob Smith", "bob@email.com")
        self.assertEqual(result, "Success: Member 'Bob Smith' added with ID 2!")
        self.assertEqual(len(self.library.members), 2)

    def test_add_member_duplicate_email(self):
        result = self.library.add_member("Alice Clone", "alice@email.com")
        self.assertEqual(result, "Error: Member with email alice@email.com already exists!")

    def test_borrow_book_success(self):
        result = self.library.borrow_book(1, "978-1")
        self.assertEqual(result, "Success: 'The Great Gatsby' borrowed by Alice Johnson!")
        self.assertEqual(self.library.books["978-1"]["available_copies"], 4)
        self.assertIn("978-1", self.library.members[0]["borrowed_books"])

    def test_borrow_book_max_limit(self):
        self.library.add_book("978-2", "1984", "George Orwell", "Fiction", 3)
        self.library.add_book("978-3", "Sapiens", "Yuval Noah Harari", "Non-Fiction", 4)
        self.library.add_book("978-4", "The Hobbit", "J.R.R. Tolkien", "Fiction", 2)
        self.library.borrow_book(1, "978-1")
        self.library.borrow_book(1, "978-2")
        self.library.borrow_book(1, "978-3")
        result = self.library.borrow_book(1, "978-4")
        self.assertEqual(result, "Error: Member has reached maximum borrowing limit (3 books)!")

    def test_return_book_success(self):
        self.library.borrow_book(1, "978-1")
        result = self.library.return_book(1, "978-1")
        self.assertEqual(result, "Success: 'The Great Gatsby' returned by Alice Johnson!")
        self.assertEqual(self.library.books["978-1"]["available_copies"], 5)
        self.assertNotIn("978-1", self.library.members[0]["borrowed_books"])

    def test_delete_book_borrowed(self):
        self.library.borrow_book(1, "978-1")
        result = self.library.delete_book("978-1")
        self.assertEqual(result, "Error: Cannot delete book. Some copies are currently borrowed!")

    def test_delete_member_with_borrowed_books(self):
        self.library.borrow_book(1, "978-1")
        result = self.library.delete_member(1)
        self.assertEqual(result, "Error: Cannot delete member. They have 1 borrowed book(s)!")

if __name__ == '__main__':
    unittest.main()
