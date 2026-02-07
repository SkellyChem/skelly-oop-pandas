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
        # Finds the current year and subtracts the published_year of the book to find the age of the book in years
        current_year = datetime.now().year
        book_age = current_year - self.published_year
        return book_age
    
    def is_long(self):
        # Finds number of pages in the book and returns True if it is greater than 300 and False otherwise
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
        # Check if the book_id of the input book already exists in the library data. If it does, return an error message. If it does not, add a new row to the library data with the information from the input book and update the size and authors attributes accordingly.
        if book.book_id in self.data['book_id'].values:
            return f'Error: book_id {book.book_id} is already in the library'
        # If the book_id is not already in the library, we can create a new row with the information from the input book and append it to the DataFrame. After that, we update the size and authors attributes based on the new state of the data.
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
        # Check if the book_id exists in the library data. If it does not, return an error message. If it does, remove the corresponding row from the DataFrame and update the size and authors attributes accordingly.
        if book_id not in self.data['book_id'].values:
            return f'Error: book_id {book_id} is not in the library'
        # If the book_id does exist, we can use boolean indexing to filter the DataFrame for rows where the 'book_id' column does not match the input book_id, effectively removing that row from the DataFrame. After that, we update the size and authors attributes based on the new state of the data.
        else:
            self.data = self.data[self.data['book_id'] != book_id]
            self.size = len(self.data)
            self.authors = self.data['author'].nunique()

    def get_books_by_author(self, author):
        # Use boolean indexing to filter the library data for rows where the 'author' column matches the input author
        books_by_author = self.data[self.data['author'] == author]
        # If the resulting DataFrame is empty, return a message indicating that there are no books by that author in the library. Otherwise, return the filtered DataFrame.
        if books_by_author.empty:
            return f"No books by {author} in library."
        return books_by_author
    
    
    def get_genre_count(self):
        # Use value_counts to count the number of books in each genre and return that Series
        genre_count = self.data['genre'].value_counts()
        return genre_count
    
    def get_book_summary(self, book_id):
        # 1. Check if the book_id exists in the library data
        if book_id not in self.data['book_id'].values:
            return f'No matching book in the library'
        # 2. If it does exist, pull the relevant information and format the summary string
        else:
            book_info = self.data[self.data['book_id'] == book_id].iloc[0]
            summary = f"Book ID {book_info['book_id']}: {book_info['title']} by {book_info['author']} has {book_info['pages']} pages. It was first published in {book_info['published_year']} and belongs to the {book_info['genre']} genre."
            return summary
        
    def __str__(self):
        # Find the oldest book in the library
        oldest_idx = self.data['published_year'].idxmin()
        oldest_book = self.data.loc[oldest_idx]

        # Pull the specific pieces of info from that row
        title = oldest_book['title']
        author = oldest_book['author']
        year = oldest_book['published_year']

        # Return the formatted string as requested
        return (f"There are {self.size} books in the library by {self.authors} unique authors. "
                f"The oldest book in the library is {title} by {author} published in {year}.")

print("Library class and Book class have been defined successfully.")