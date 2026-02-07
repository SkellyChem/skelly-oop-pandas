## Import necessary libraries
import pandas as pd
from datetime import datetime

## Book Class
class Book:
    def __init__(self, book_id, title, author, genre, pages, published_year):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.genre = genre
        self.pages = pages
        self.published_year = published_year
    
    def get_age(self):
        current_year = datetime.now().year
        book_age = current_year - self.published_year
        return book_age
    
    def is_long(self):
        book_length = self.pages
        if self.pages > 300:
            is_long = True
        else:
            is_long = False
        return is_long
    
    def summary(self):
        return f'{self.title} by {self.author} has {self.pages}. It was first published in {self.published_year} and belongs to the {self.genre} genre'


class Library:
    def __init__(self, data, size, authors):
        self.data = data
        self.size = size
        self.authors = authors
    
    def add_book(self, book):
        if book.book_id in self.data['book_id'].values:
            return f'Error: book_id {book.book_id} is already in the library'
        else:
            new_row = [
            book.book_id, 
            book.title, 
            book.author, 
            book.genre, 
            book.pages, 
            book.published_year
            ]
            self.data.loc[len(self.data)] = new_row
            self.size = len(self.data)
            self.authors = self.data['author'].nunique()
    
    def remove_book(self, book_id):
        if book_id not in self.data['book_id'].values:
            return f'Error: book_id {book_id} is not in the library'
        else:
            self.data = self.data[self.data['book_id'] != book_id]
            self.size = len(self.data)
            self.authors = self.data['author'].nunique()

    def get_books_by_author(self, author):
        books_by_author = self.data[self.data['author'] == author]
        if books_by_author.empty:
            return f"No books by {author} in library."
        return books_by_author
    
    
    def get_genre_count(self):
        genre_count = self.data['genre'].value_counts()
        return genre_count
    
    def get_book_summary(self, book_id):
        if book_id not in self.data['book_id'].values:
            return f'No matching book in the library'
        else:
            book_info = self.data[self.data['book_id'] == book_id].iloc[0]
            summary = f"Book ID {book_info['book_id']}: {book_info['title']} by {book_info['author']} has {book_info['pages']} pages. It was first published in {book_info['published_year']} and belongs to the {book_info['genre']} genre."
            return summary
    def __str__(self):
        oldest_idx = self.data['published_year'].idxmin()
        oldest_book = self.data.loc[oldest_idx]

        # 2. Pull the specific pieces of info from that row
        title = oldest_book['title']
        author = oldest_book['author']
        year = oldest_book['published_year']

        # 3. Return the formatted string as requested
        return (f"There are {self.size} books in the library by {self.authors} unique authors. "
                f"The oldest book in the library is {title} by {author} published in {year}.")
    