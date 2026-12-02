from book import Book
from library import Library

def add_book():
    title = input("Enter your book's title: ")
    author = input("Enter the author's name: ")
    genre = input("Enter the genre: ")

    new_book = Book(title, author, genre)

    Library.add_book(new_book)

def list_books():
    for book in library.books:
        print(f'Title: {book.title}, {book.author}, {book.genre}, \n{book.get_state()}')

def display_menu():
    print('1. Add Book')
    print('2. Remove Book')
    print('3. List ALL Books')
    print('4. Find Book')
    print('5. Exit')

def main():
    while(True):
        display_menu()
        selection = int(input('Selection: '))

        match selection:
            case 1:
                add_book()
            case 3:
                list_books()
            case 5:
                exit

if __name__ == '__main__':
    main()
