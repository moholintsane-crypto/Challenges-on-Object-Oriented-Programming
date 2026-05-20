class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title, author):
        new_book = Book(title, author)
        self.books.append(new_book)
        print(f"Book '{title}' added.")

    def display_books(self):
        print("\nAvailable Books:")
        for book in self.books:
            status = "Available" if book.is_available else "Borrowed"
            print(f"- {book.title} by {book.author} [{status}]")

# Example usage
my_library = Library()
my_library.add_book("Python Basics", "John Doe")
my_library.display_books()
