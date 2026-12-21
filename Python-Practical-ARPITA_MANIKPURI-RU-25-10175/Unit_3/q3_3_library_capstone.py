# Name: ARPITA MANIKPURI | ERP/Roll No: RU-25-10175 | Unit: 3 | Question: 3.3
# OOP Library Management Capstone (composition + class/static methods)
from datetime import date, timedelta

class LibraryError(Exception):
    pass

class Book:
    def __init__(self, isbn, title, author):
        if not Book.validate_isbn(isbn):
            raise LibraryError(f"Invalid ISBN-13: {isbn}")
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        """ISBN-13 check: weighted digit sum (1,3,1,3...) must be divisible by 10."""
        if len(isbn) != 13 or not isbn.isdigit():
            return False
        total = sum(int(d) * (1 if i % 2 == 0 else 3) for i, d in enumerate(isbn))
        return total % 10 == 0

    def __str__(self):
        status = "Available" if self.available else "Issued"
        return f"{self.title} by {self.author} [{self.isbn}] - {status}"

class Member:
    MAX_BOOKS = 3

    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed = []          # list of ISBNs
        self.fine_balance = 0.0

class Library:
    FINE_PER_DAY = 5.0
    _default_loan_days = 14

    def __init__(self):
        self.catalog = {}           # isbn -> Book
        self.members = {}           # id -> Member
        self.loans = {}             # isbn -> (member_id, issue_date)
        self.log = []

    @classmethod
    def default_loan_days(cls):
        return cls._default_loan_days

    def _log(self, text):
        self.log.append(f"{date.today()} {text}")

    def add_book(self, book):
        self.catalog[book.isbn] = book
        self._log(f"ADD {book.isbn}")

    def add_member(self, member):
        self.members[member.member_id] = member

    def search(self, keyword):
        kw = keyword.lower()
        return [b for b in self.catalog.values()
                if kw in b.title.lower() or kw in b.author.lower()]

    def issue(self, member_id, isbn, on=None):
        on = on or date.today()
        member = self.members.get(member_id)
        book = self.catalog.get(isbn)
        if member is None or book is None:
            raise LibraryError("Unknown member or book.")
        if not book.available:
            raise LibraryError(f"'{book.title}' is currently unavailable.")
        if len(member.borrowed) >= Member.MAX_BOOKS:
            raise LibraryError(f"{member.name} reached the limit of {Member.MAX_BOOKS} books.")
        if member.fine_balance > 0:
            raise LibraryError(f"{member.name} has unpaid fines of {member.fine_balance:.2f}.")
        book.available = False
        member.borrowed.append(isbn)
        self.loans[isbn] = (member_id, on)
        self._log(f"ISSUE {isbn} to {member_id}")
        return on + timedelta(days=self.default_loan_days())

    def return_book(self, isbn, on=None):
        on = on or date.today()
        if isbn not in self.loans:
            raise LibraryError("This book is not on loan.")
        member_id, issued = self.loans.pop(isbn)
        member = self.members[member_id]
        due = issued + timedelta(days=self.default_loan_days())
        late_days = max(0, (on - due).days)
        fine = late_days * self.FINE_PER_DAY
        member.fine_balance += fine
        member.borrowed.remove(isbn)
        self.catalog[isbn].available = True
        self._log(f"RETURN {isbn} by {member_id} late={late_days}d fine={fine:.2f}")
        return fine

if __name__ == "__main__":
    lib = Library()
    for isbn, title, author in [
        ("9780306406157", "Introduction to Algorithms", "Cormen"),
        ("9780134685991", "Effective Java", "Bloch"),
        ("9780131103627", "The C Programming Language", "Kernighan"),
    ]:
        lib.add_book(Book(isbn, title, author))
    try:
        lib.add_book(Book("1234567890123", "Bad Book", "Nobody"))
    except LibraryError as e:
        print("Rejected:", e)

    lib.add_member(Member("M1", "Asha"))
    lib.add_member(Member("M2", "Dev"))

    start = date(2026, 12, 1)
    print("Due on:", lib.issue("M1", "9780306406157", on=start))
    try:
        lib.issue("M2", "9780306406157", on=start)
    except LibraryError as e:
        print("Error:", e)

    print("\nSearch 'effective':", [str(b) for b in lib.search("effective")])
    fine = lib.return_book("9780306406157", on=date(2026, 12, 25))
    print(f"Returned late. Fine charged: {fine:.2f}")
    print("Member M1 fine balance:", lib.members["M1"].fine_balance)
    print("\nTransaction log:")
    for entry in lib.log:
        print("  ", entry)
