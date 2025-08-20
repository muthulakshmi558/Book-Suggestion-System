from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

# Fake book database
books = [
    {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "year": 1925},
    {"title": "1984", "author": "George Orwell", "year": 1949},
    {"title": "To Kill a Mockingbird", "author": "Harper Lee", "year": 1960},
    {"title": "Pride and Prejudice", "author": "Jane Austen", "year": 1813},
    {"title": "The Catcher in the Rye", "author": "J.D. Salinger", "year": 1951},
    {"title": "The Hobbit", "author": "J.R.R. Tolkien", "year": 1937},
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/book/suggest", methods=["GET"])
def suggest_book():
    return jsonify(random.choice(books))

if __name__ == "__main__":
    app.run(debug=True)
