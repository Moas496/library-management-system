import unittest
from classes import Book, Member, Library


class TestLibrarySystem(unittest.TestCase):
    def setUp(self):
        # Her laver vi et lille bibliotek før hver test
        self.library = Library()
        self.book = Book(1, "Harry Potter", "J.K Rowling", 3)
        self.member = Member(1, "Ali")

        self.library.add_book(self.book)
        self.library.add_member(self.member)

    def test_add_book(self):
        self.assertIn(1, self.library.books)

    def test_add_member(self):
        self.assertIn(1, self.library.members)

    def test_issue_book(self):
        self.library.issue_book(1, 1)
        self.assertEqual(self.library.books[1].copies, 2)
        self.assertIn(1, self.library.members[1].borrowed_books)

    def test_return_book(self):
        self.library.issue_book(1, 1)
        self.library.return_book(1, 1)
        self.assertEqual(self.library.books[1].copies, 3)
        self.assertNotIn(1, self.library.members[1].borrowed_books)

    def test_update_book(self):
        self.library.update_book(1, "New Title", "New Author", 5)
        self.assertEqual(self.library.books[1].title, "New Title")
        self.assertEqual(self.library.books[1].author, "New Author")
        self.assertEqual(self.library.books[1].copies, 5)

    def test_update_member(self):
        self.library.update_member(1, "New Name")
        self.assertEqual(self.library.members[1].name, "New Name")

    def test_remove_book(self):
        self.library.remove_book(1)
        self.assertNotIn(1, self.library.books)

    def test_remove_member(self):
        self.library.remove_member(1)
        self.assertNotIn(1, self.library.members)


if __name__ == "__main__":
    unittest.main()

