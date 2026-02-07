## Import libraries
import pandas as pd
from digital_library import Book, Library

## Read in data (this code reads data directly from GitHub)
url = 'https://raw.githubusercontent.com/Stat386-Fall-2025/Data/refs/heads/master/library_books.csv'
data = pd.read_csv(url)

book1 = Book("1310", "The Hobbit", "J.R.R. Tolkien", "Fantasy", 310, 1937)
book2 = Book("1311", "1984", "George Orwell", "Dystopian", 328, 1949)

# Test the methods of the Book class
print(book1.summary())
print(book1.get_age())
print(book1.is_long())
print(book2.summary())
print(book2.get_age())
print(book2.is_long())

# Create a Library instance using the data read in from GitHub and test the methods of the Library class
df = pd.read_csv(url)
library = Library(df, len(df), df['author'].nunique())

# Test the methods of the Library class
print(library.add_book(book1))
print(library.add_book(book2))
print(library.remove_book("1310"))
print(library.remove_book("1000000"))
print(library.get_books_by_author("J.R.R. Tolkien"))
print(library.get_books_by_author('Jerickamo Sloppenheim'))
print(library.get_genre_count())
print(library.get_book_summary('1311'))
print(library.get_book_summary('1310'))
print(library)