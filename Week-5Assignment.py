class book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.is_read = False
        
    def describe_book(self):
        print(f"'{self.title}' by {self.author} has {self.pages} pages.")
        
    def read_book(self):
        if not self.is_read:
            self.is_read = True
        print(f"You have read '{self.title}'.")

class Ebook(book):
    def __init__(self, title, author, pages, file_size):
        super().__init__(title, author, pages)
        self.file_size = file_size  # in MB

    def describe_ebook(self):
        super().describe_book()
        print(f"File size: {self.file_size}MB")
    def get_details(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Pages: {self.pages}")
        print(f"File size: {self.file_size}MB")

# Create a list of books
books = [
    book("The Great Gatsby", "F. Scott Fitzgerald", 100),
    book("The Catcher in the Rye", "J.D. Salinger", 120),
    book("To Kill a Mockingbird", "Harper Lee", 120),
    book("1984", "George Orwell", 100),
]

# Create an ebook object
ebook = Ebook("The Catcher in the Rye", "J.D. Salinger", 120, 10)

# Create a list of ebooks
ebooks = [
    Ebook("The Great Gatsby", "F. Scott Fitzgerald", 100, 10),
    Ebook("The Catcher in the Rye", "J.D. Salinger", 120, 10),
    Ebook("To Kill a Mockingbird", "Harper Lee", 120, 10),
    Ebook("1984", "George Orwell", 100, 10),
]

book.describe_book(books[0])
book.read_book(books[0])
book.read_book(books[1])
book.read_book(books[2])
book.read_book(books[3])
book.describe_book(ebooks[0])
ebook.describe_ebook()
ebook.get_details()



#Activity 2

class vehicle:
    def __init__(self, make, model):
        self.make = make
        self.model = model
    
    def move(self):
        print(f"The {self.make} {self.model} is moving.")

class Car(vehicle):
    def __init__(self, make, model, year):
        super().__init__(make, model)
        self.year = year

    def move(self):
        super().move()
        print(f"The car {self.make} {self.model} ({self.year}) is driving on the road.")
        
class Plane(vehicle):
    def __init__(self, make, model, year):
        super().__init__(make, model)
        self.year = year
    def move(self):
        print(f"The plane {self.make} {self.model} is flying in the sky.")

car1 = Car ("Toyota", "Harrier", 2025)
plane1 = Plane("Boeing", "747", 2025)

vehicles = [car1, plane1]

for v in vehicles:
    v.move()


