class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display_info(self):
        print(f"Title: {self.title}, Author: {self.author}, Price: {self.price}")

    def update_price(self, new_price):
        self.price = new_price
        print(f"Price updated to: {self.price}")


book1 = Book("Python Programming", "XYZ", 500)
book1.display_info()

book1.update_price(600)
book1.display_info()
