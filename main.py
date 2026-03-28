from classes import Book, Member, Library

# Lav bibliotek
library = Library()

# Lav bøger
book1 = Book(1, "Harry Potter", "J.K Rowling", 3)
book2 = Book(2, "Python Basics", "Ali Khan", 2)

# Lav medlemmer
member1 = Member(1, "Ali")
member2 = Member(2, "Sara")

# Tilføj bøger og medlemmer
library.add_book(book1)
library.add_book(book2)
library.add_member(member1)
library.add_member(member2)

# Vis alle bøger
print("\n---- ALLE BØGER ----")
library.display_books()

# Vis alle medlemmer
print("\n---- ALLE MEDLEMMER ----")
library.display_members()

# Opdater bog
print("\n---- UPDATE BOOK ----")
library.update_book(2, "Python for Beginners", "Ali Khan", 5)
library.display_books()

# Opdater medlem
print("\n---- UPDATE MEMBER ----")
library.update_member(2, "Sara Ahmed")
library.display_members()

# Udlån bog
print("\n---- ISSUE BOOK ----")
library.issue_book(1, 1)
library.display_books()
library.display_members()

# Returner bog
print("\n---- RETURN BOOK ----")
library.return_book(1, 1)
library.display_books()
library.display_members()

# Søg efter bog
print("\n---- SEARCH BOOK ----")
results = library.search_books("python")
for book in results:
    book.display_info()
    print("-" * 20)

# Fjern bog
print("\n---- REMOVE BOOK ----")
library.remove_book(2)
library.display_books()

# Fjern medlem
print("\n---- REMOVE MEMBER ----")
library.remove_member(2)
library.display_members()