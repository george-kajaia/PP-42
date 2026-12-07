from book_repository import BookRepository
from models import Book

if __name__ == "__main__":
    repo = BookRepository()
    repo.create_engine()

    repo.add_book(title="The Great Gatsby", author="F. Scott Fitzgerald", price=10.99, published_year=1925, in_stock=True)
    repo.add_book(title="To Kill a Mockingbird", author="Harper Lee", price=12.99, published_year=1960, in_stock=True)
    repo.add_book(title="1984", author="George Orwell", price=11.99, published_year=1949, in_stock=False)
    repo.add_book(title="Pride and Prejudice", author="Jane Austen", price=13.99, published_year=1813, in_stock=True)
    repo.add_book(title="The Catcher in the Rye", author="J.D. Salinger", price=14.99, published_year=1951, in_stock=False)

    books = all_books = repo.get_all_books()
    print("\nAll books:")
    for book in books:
        print(f"Title: {book.title}, Author: {book.author}, Price: {book.price}, Published Year: {book.published_year}, In Stock: {book.in_stock}")

    books = repo.get_available_books(True)
    print("\nAvailable books:")
    for book in books:
        print(f"Title: {book.title}, Author: {book.author}, Price: {book.price}, Published Year: {book.published_year}, In Stock: {book.in_stock}")

    books = repo.find_books_by_author("George Orwell")
    print("\nBooks by George Orwell:")    
    for book in books:
        print(f"Title: {book.title}, Author: {book.author}, Price: {book.price}, Published Year: {book.published_year}, In Stock: {book.in_stock}")

    repo.borrow_book(23)

    repo.delete_book(21)