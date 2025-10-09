from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app = FastAPI(title="Лабка 4")
class Book(BaseModel):
    id: int | None = None
    title: str
    author: str
    year: int
books = [
    {"id": 1, "title": "Война и мир", "author": "Л. Толстой", "year": 1869},
    {"id": 2, "title": "Преступление и наказание", "author": "Ф. Достоевский", "year": 1866}
]
@app.get("/books")
def get_books():
    return books
@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="Книга не найдена")
@app.post("/books")
def add_book(new_book: Book):
    new_id = max([b["id"] for b in books], default=0) + 1
    book_data = new_book.dict()
    book_data["id"] = new_id
    books.append(book_data)
    return book_data
@app.put("/books/{book_id}")
def update_book(book_id: int, updated: Book):
    for book in books:
        if book["id"] == book_id:
            book["title"] = updated.title
            book["author"] = updated.author
            book["year"] = updated.year
            return book
    raise HTTPException(status_code=404, detail="Книга не найдена")
@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return {"message": "Книга удалена"}
    raise HTTPException(status_code=404, detail="Книга не найдена")