class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def get_info(self):
        return f"{self.title} by {self.author}, published in {self.year}"
book1 = Book("basketball life ", "caleb", 1999)
book2 = Book("football life ", "john", 2000)

print(book1.get_info())
print(book2.get_info())
