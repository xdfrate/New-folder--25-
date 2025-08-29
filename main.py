class Library:

    def __init__(self, list_of_books, name):
        self.bookslist = list_of_books
        self.name = name
        self.lendDict = {}

    def displayBooks(self):
        print(f"We have the following books in our library: {self.name}")
        for book in self.bookslist:
            print(book)

    def lendbook(self, user, book):
        if book not in self.bookslist:
            print("sorry, we do not have that book")
        elif book in self.lendDict:
            print(f"the book is already being used by {self.lendDict[book]}")
        else:
            self.lendDict[book] = user
            print(
                "lender-book database has been updated, you can now take the book now"
            )
    def addBook(self, book):
        self.bookslist.append(book)
        print(f"{book} has been added to the booklist.")
    
    def returnBook(self, book):
        if book in self.lendDict:
            del self.lendDict[book]
            print("book has been returned")
        else:
            print("That book wasnt borrowed from us.")

if __name__ == '__main__':
    books = Library([])
