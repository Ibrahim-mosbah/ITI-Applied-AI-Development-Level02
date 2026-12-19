class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True


class Member:
    def __init__(self, name, limit):
        self.name = name
        self.limit = limit
        self.borrowed = []

    def borrow(self, book):
        if not book.available:
            return 'Not available'
        if len(self.borrowed) >= self.limit:
            return 'Limit reached'
        book.available = False
        self.borrowed.append(book)
        return 'OK'

    def return_book(self, title):
        for b in self.borrowed:
            if b.title == title:
                b.available = True
                self.borrowed.remove(b)
                return 'Returned'
        return 'Not found'


if __name__ == '__main__':
    b1 = Book("Python", "Ali")
    b2 = Book("Java", "Sara")
    b3 = Book("DB", "Omar")
    m = Member("Ahmed", 2)

    print(f"Borrow {b1.title}: {m.borrow(b1)}")
    print(f"Borrow {b2.title}: {m.borrow(b2)}")
    print(f"Borrow {b3.title}: {m.borrow(b3)}")
    print(f"Return {b1.title}: {m.return_book(b1.title)}")
    print(f"Borrow {b3.title}: {m.borrow(b3)}")
    print(f"{m.name} has {len(m.borrowed)} books")
