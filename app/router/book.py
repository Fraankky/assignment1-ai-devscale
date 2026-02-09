from app.models.database import Books
from app.models.engine import get_db
from app.schema.books import BooksResponse, BooksRequest
from sqlmodel import select
from fastapi import APIRouter, Depends, status, HTTPException

book_router = APIRouter(
    prefix="/books",
    tags=["Books"]
)

@book_router.get("/", status_code=status.HTTP_200_OK, response_model=list[BooksResponse])
def get_books(db =Depends(get_db)):
    
    stmt = select(Books)
    results = db.exec(stmt)
    books = results.all()
    
    return books

@book_router.post("/", status_code=status.HTTP_201_CREATED, response_model=BooksRequest)
def create_book(body: BooksRequest, db =Depends(get_db)):
    try :    
        new_book = Books(name=body.name, author=body.author, description=body.description)
        db.add(new_book)
        db.commit()
        db.refresh(new_book)
    
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    
    return new_book

