from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List

app = FastAPI()

class Book(BaseModel):
    id: int
    title: str = Field(..., min_length=1)
    author: str = Field(..., min_length=1)
    year: int = Field(..., gt=0)

books: List[Book] = []

@app.get("/")
async def root():
    return {"message": "Welcome to the FastAPI Books API"}

@app.get("/books", response_model=List[Book])
async def list_books():
    return books

@app.post("/books", response_model=Book, status_code=201)
async def create_book(book: Book):
    if any(b.id == book.id for b in books):
        raise HTTPException(status_code=400, detail="Book with this id already exists")
    books.append(book)
    return book

@app.get("/books/{book_id}", response_model=Book)
async def get_book(book_id: int):
    for book in books:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")

@app.put("/books/{book_id}", response_model=Book)
async def update_book(book_id: int, updated: Book):
    for i, book in enumerate(books):
        if book.id == book_id:
            books[i] = updated
            return updated
    raise HTTPException(status_code=404, detail="Book not found")

@app.delete("/books/{book_id}", status_code=204)
async def delete_book(book_id: int):
    for i, book in enumerate(books):
        if book.id == book_id:
            books.pop(i)
            return
    raise HTTPException(status_code=404, detail="Book not found")
