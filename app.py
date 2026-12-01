import socket
from flask import Flask, jsonify

app = Flask(__name__)
VERSION = "1.0"

books = [
    {"id": 1, "title": "Learning Python"},
    {"id": 2, "title": "Cloud Computing"},
    {"id": 3, "title": "DevOps Fundamentals"}
]


@app.get("/")
def home():
    return jsonify(
        application="University Book API",
        version=VERSION,
        hostname=socket.gethostname()
    )


@app.get("/books")
def list_books():
    return jsonify(books)


@app.get("/books/<int:book_id>")
def get_book(book_id):
    book = next(
        (b for b in books if b["id"] == book_id),
        None
    )

    if book is None:
        return jsonify(error="Book not found"), 404

    return jsonify(book)


@app.get("/health")
def health():
    return jsonify(status="healthy")