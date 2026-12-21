from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from schema import BookResponseSchema, BookSchema
from database import get_db, engine
from models.books import Book, Base

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get('/books', response_model=BookResponseSchema)
def get_books(db: Session = Depends(get_db)):
    
    stmt = select(Book).order_by(Book.id).limit(10)
    result = db.scalars(stmt).all()

    print(result)
    if result is None or len(result) == 0:
        raise HTTPException(status_code=404, detail="No Books found")
    return {
        'Books': result
    }
    

@app.get('/books/{book_id}', response_model=BookSchema)
def get_book_details(book_id: int, db: Session = Depends(get_db)):
    stmt = select(Book).where(Book.id == book_id)
    book = db.scalars(stmt).first()

    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")

    return BookSchema(id=book.id, title=book.title, author=book.author, pages=book.pages, is_available=book.is_available)


@app.get('/Books', response_model=BookResponseSchema)
def get_available_books(is_available: bool, db: Session = Depends(get_db)):
    stmt = select(Book).where(Book.is_available == is_available).order_by(Book.id).limit(10)
    result = db.scalars(stmt).all()

    print(result)
    if result is None or len(result) == 0:
        raise HTTPException(status_code=404, detail="No Books found")
    return {
        'Books': result
    }
