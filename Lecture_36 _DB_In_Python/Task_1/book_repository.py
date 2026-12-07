from requests import session
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session
from models import Book
from models import Base


class BookRepository:
    def __init__(self):
        self.database_url = "postgresql+psycopg://postgres:123@localhost:5432/library"

    def create_engine(self):
        self.engine = create_engine(self.database_url, echo=True)
        Base.metadata.create_all(self.engine)

    def add_book(self, title, author, price, published_year, in_stock=False):
        with Session(self.engine) as session:
            book = Book(title=title, author=author, price=price, published_year=published_year, in_stock=in_stock)
            session.add(book)
            session.commit()

    def get_all_books(self):
        with Session(self.engine) as session:
            return session.query(Book).all()

    def get_available_books(self, is_available):
        with Session(self.engine) as session:
            return session.query(Book).filter(Book.in_stock == is_available).all()

    def find_books_by_author(self, author):
        with Session(self.engine) as session:
            return session.query(Book).filter(Book.author == author).all()            

    def borrow_book(self, book_id):
        with Session(self.engine) as session:
            session.query(Book).filter(Book.id == book_id).update({"in_stock": False})
            session.commit()            
            print(f"Book with Id={book_id} borrowed successfully.")

    def delete_book(self, book_id):
        with Session(self.engine) as session:
            book = session.query(Book).filter(Book.id == book_id).first()
            
            if book is None:
                print(f"Book with Id={book_id} not found.")
                return
            
            session.delete(book)

            session.commit()
            print(f"Book with Id={book_id} deleted successfully.")
