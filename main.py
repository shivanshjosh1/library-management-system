books=[]
borrowed_books=[]

class Book:
    def __init__(self, title, author, year):
        self.title=title
        self.author=author
        self.year=year

    def add_book(self, atitle, aauthor, ayear):
        self.add_book={

            "title":atitle,
            "author":aauthor,
            "year":ayear

        }
        books.append(self.add_book)
        print("Book added successfully!")

    def show_books(self):
        if len(books)==0:
            print("No books available.")
        else:
            for i, book in enumerate(books):
                print(f"{i+1}st Book- \nTitle: {book["title"]} \nAuthor: {book["author"]} \nYear: {book["year"]} \n")

    def search_book(self, title, search_title):
        for book in books:
            if book["title"]==search_title:
                print(f"Book found! Details of your book are: \nTitle: {book["title"]} \nAuthor: {book["author"]} \nYear: {book["year"]} \n")
            else:
                print("Book not found!")

    def borrow_book(self,title, borrow_title):
        for book in books:
            if book["title"]==borrow_title:
                print(f"You have borrowed the book: \nTitle:{book["title"]} \nAuthor: {book["author"]} \nYear: {book["year"]} \n")
                borrowed_books.append(book)
            else:
                print("Book not found!")        

    def return_book(self, title, return_title):
        for book in books:
            if book["title"]==return_title:
                print(f"You have returned the book: \nTitle:{book["title"]} \nAuthor: {book["author"]} \nYear: {book["year"]} \n")
                books.append(book)
            else:
                print("Book not found!")

    def sort_books(self):
        if len(books)==0:
            print("No books available.")
        else:
            sorted_books=sorted(books, key=lambda x: x["title"])
            for book in sorted_books:
                print(f"Title: {book['title']}, Author: {book['author']}, Year: {book['year']}")

    def statistics(self):
        if len(books)==0:
            print("No books available.")
        else:
            print(f"Total number of books: {len(books)}")
            print(f"Total number of borrowed books: {len(borrowed_books)}")
            print(f"Books available for borrowing: {len(books)-len(borrowed_books)}")
            for book in books:
                print(f"Title: {book['title']}, Author: {book['author']}, Year: {book['year']}")
while True:
    a=input("Enter your choice: \n1. Add Book \n2. Show Books \n3. Search Book \n4. Borrow Book \n5. Return Book \n6. Sort Books \n7. Statistics \n8. Exit \n")

    if a=="1":
        try:
            title=input("Enter book title: ")
            author=input("Enter book author: ")
            year=int(input("Enter book year: "))
            book=Book(title, author, year)
            book.add_book(title, author, year)
        except:
            print("Invalid input. Please try again.")
    elif a=="2":
        book.show_books()
    elif a=="3":
        search_title=input("Enter book title to search: ")
        book.search_book(title, search_title)
    elif a=="4":
        borrow_title=input("Enter book title to borrow: ")
        book.borrow_book(title, borrow_title)
    elif a=="5":
        return_title=input("Enter book title to return: ")
        book.return_book(title, return_title)
    elif a=="6":
        book.sort_books()
    elif a=="7":
        book.statistics()
    elif a=="8":
        print("Exiting the program.")
        break
    else:
        print("Invalid input. Please try again!")


    
