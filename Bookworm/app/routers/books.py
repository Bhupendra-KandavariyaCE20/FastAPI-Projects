from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/books", tags=["books"])

# List of books like {"id": 1, "title": "1984", "author": "George Orwell", "available": True}
books = [
    {"id": 1, "title": "1984", "author": "George Orwell", "available": True},
    {
        "id": 2,
        "title": "To Kill a Mockingbird",
        "author": "Harper Lee",
        "available": True,
    },
    {
        "id": 3,
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald",
        "available": False,
    },
]


@router.get("/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book

    # raise error book not found in the List
    raise HTTPException(status_code=404, detail="Book not found")


@router.get("/")
def get_books():
    return books


@router.post("/")
def add_book(book: dict):
    book_id = len(books) + 1
    book["id"] = book_id
    books.append(book)
    return book
