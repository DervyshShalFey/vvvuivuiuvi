
class Book:
        
    def __init__(self, name, authors, age):
        self.name = name
        self.authors = authors
        self.age = age

    def edit(self):
        self.name = input('New name: ')
        self.authors = input('New authors: ')
        self.age = input('New age: ')
        print('Changes were done successfully!')
        
    def __str__(self):
        return(f'Name:{self.name}; Authors:{self.authors}, Year:{self.age}\n')
        
class Library:

    def edit_book(self, index):
        if 0 < index <= len(self.books):
            self.books[index-1].edit()
        else:
            print('Nonono mister fish')

    def __init__(self, name, adress):
          self.name = name
          self.adress = adress
          self.books = []

    def add_book(self):
          name = input('Book\'s name?')
          authors = input('Authors?')
          age = input('Age?')
          book = Book(name, authors, age)
          self.books.append(book)
    
    def remove_book(self, removal):
         if 0 < removal <= len(self.books):
            self.books.pop(removal-1)
         else:
              print('\nNonono mister fish')
    
    def show_books(self):
        countthing = 0

        for book in self.books:
            countthing += 1
            print(countthing, end = '. ')
            print(book)
    
    def search_through_book_name(self):
         name = input('Insert book name:')
         is_found = False
         for book in self.books:
            if name == book.name:
                print(book)
                is_found = True
         if is_found == False:
            print('Nonono mister fish')
    
    def search_through_book_author(self):
         author = input('Insert author\'s name:')
         is_found = False
         for book in self.books:
            if author == book.authors:
                print(book)
                is_found = True
         if is_found == False:
                 print('Nonono mister fish')
    
    def __str__(self):
        return(f'\nName:{self.name}; Adress:{self.adress}, Books:{self.books}')
lib = Library('lib', 'idkwhere')
def main():
    while True:

        print('\nyo, what u wanna do\n1.Add book\n2.Remove book\n3.Edit book\n4.Show books\n5.Search a book through its name\n6.Search a book through its author\n(To leave type anything else)')
        thingimusindformatchcase = input('>')
        match thingimusindformatchcase:
            case '1':
                lib.add_book()
            case '2':
                lib.show_books()
                try:
                    removal = int(input('Insert No of book u want to remove:'))
                    lib.remove_book(removal)
                except:
                    print('NUMBERS ONLY')
            case '3':
                lib.show_books()
                try:
                    x = int(input('Which book to edit?'))
                    lib.edit_book(x)       
                except:
                    print('oh')
                
            case '4':
                lib.show_books()
            case '5':
                lib.search_through_book_name()
            case '6':
                lib.search_through_book_author()
            case _:
                break

if __name__ == '__main__':
    main()