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
    pass


        

