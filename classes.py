# Base klasse for objekter der kan vise info
class ItemInfo:
    def display_info(self):
        pass


# Klasse for en bog
class Book(ItemInfo):
    def __init__(self, book_id, title, author, copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.copies = copies

    def display_info(self):
        print(f"Bog ID: {self.book_id}")
        print(f"Titel: {self.title}")
        print(f"Forfatter: {self.author}")
        print(f"Eksemplarer: {self.copies}")


# Klasse for et medlem
class Member(ItemInfo):
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, book_id):
        self.borrowed_books.append(book_id)

    def return_book(self, book_id):
        self.borrowed_books.remove(book_id)

    def display_info(self):
        print(f"Medlem ID: {self.member_id}")
        print(f"Navn: {self.name}")
        print(f"Lånte bøger: {self.borrowed_books}")


# Klasse for biblioteket
class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

    # -------- BOOK MANAGEMENT --------
    def add_book(self, book):
        self.books[book.book_id] = book

    def remove_book(self, book_id):
        if book_id in self.books:
            del self.books[book_id]
            print("Bog fjernet!")
        else:
            print("Bog findes ikke!")

    def update_book(self, book_id, title, author, copies):
        if book_id in self.books:
            self.books[book_id].title = title
            self.books[book_id].author = author
            self.books[book_id].copies = copies
            print("Bog opdateret!")

    def display_books(self):
        if len(self.books) == 0:
            print("Ingen bøger i biblioteket.")
        else:
            for book in self.books.values():
                book.display_info()
                print("-" * 20)

    # -------- MEMBER MANAGEMENT --------
    def add_member(self, member):
        self.members[member.member_id] = member

    def remove_member(self, member_id):
        if member_id in self.members:
            del self.members[member_id]
            print("Medlem fjernet!")

    def update_member(self, member_id, name):
        if member_id in self.members:
            self.members[member_id].name = name

    def display_members(self):
        if len(self.members) == 0:
            print("Ingen medlemmer i biblioteket.")
        else:
            for member in self.members.values():
                member.display_info()
                print("-" * 20)

    # -------- ISSUE / RETURN --------
    def issue_book(self, member_id, book_id):
        if book_id in self.books and member_id in self.members:
            book = self.books[book_id]
            member = self.members[member_id]

            if book.copies > 0:
                book.copies -= 1
                member.borrow_book(book_id)
                print("Bog udlånt!")
            else:
                print("Ingen eksemplarer!")

    def return_book(self, member_id, book_id):
        if book_id in self.books and member_id in self.members:
            book = self.books[book_id]
            member = self.members[member_id]

            if book_id in member.borrowed_books:
                member.return_book(book_id)
                book.copies += 1
                print("Bog returneret!")

    # -------- SEARCH --------
    def search_books(self, keyword):
        results = []
        for book in self.books.values():
            if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower():
                results.append(book)
        return results