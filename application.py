#Module 4 Lab - Case Study: Python APIs
#Carly Grubbs

# importing the libraries (tools) needed
from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy

# setting up flask
app = Flask(__name__)

#Creating a link to the database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
db = SQLAlchemy(app)

# creating all the field in the database by defining all the columns
class Books(db.Model):
    id = db.Column(db.Integer, primary_key=True) # this is automatically assigned and is a primary key
    book_name = db.Column(db.String(80), nullable=False) # this field cannot be null
    author = db.Column(db.String(80), nullable=True) # this field cannot be null
    publisher = db.Column(db.String(120), nullable=True) # this field cannot be null

# passing the information from the database to self and this will is what will be displayed when viewing the website
    def __repr__(self):
        return f"Book {self.id} is '{self.book_name}' by {self.author}.  Publishsed by {self.publisher}."

# this will be dislayed when the user views the home website
@app.route('/')
def index():
    return 'Hello!'

# returns all the books records in the database
@app.route('/books')
def get_books():
    books = Books.query.all()
    output = []
    for book in books:
        book_data = {'ID#': book.id, 'Book Name:': book.book_name, 'Author:': book.author, 'Publisher:': book.publisher}
        output.append(book_data)
    return {"books": output}

# how the information will be displayed on each one of their own pages
@app.route('/books/<id>')
def get_book(id):
    book = Books.query.get_or_404(id)
    return {'ID# ': book.id, 'Book Name: ': book.book_name, 'Author: ': book.author, 'Publisher: ': book.publisher}

# using Postman to add records to the database
@app.route('/books', methods=['POST'])
def add_book():
    book = Books(
        book_name=request.json['book_name'],
        author=request.json.get('author'),
        publisher=request.json.get('publisher')
    )
    db.session.add(book)
    db.session.commit()
    return {'ID#': book.id}

# using Postman to delete records from the database
@app.route('/books/<id>', methods=['DELETE'])
def delete_book(id):
    book = Books.query.get(id)
    if book is None:
        return {"Error": "not found"}
    db.session.delete(book)
    db.session.commit()
    return {"message": "yeet!@"}

# setting up the database using flask
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)