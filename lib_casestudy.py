class Library:
    def __init__(self, book_list):
        self.books = book_list

    def display_available_books(self):
        print("\nAvailable Books:")
        for book in self.books:
            print(f" - {book}")

    def borrow_book(self, book_name):
        if book_name in self.books:
            print(f"You have borrowed '{book_name}'. Please return it on time.")
            self.books.remove(book_name)
        else:
            print("Sorry, this book is currently unavailable.")

    def return_book(self, book_name):
        self.books.append(book_name)
        print(f"Thanks for returning '{book_name}'!")

class Student:
    def request_book(self):
        self.book = input("Enter the name of the book you want to borrow: ")
        return self.book

    def return_book(self):
        self.book = input("Enter the name of the book you are returning: ")
        return self.book

# Initialization
central_library = Library(["Python Basics", "Algorithms 101", "Data Science", "Machine Learning"])
student = Student()

while True:
    print("\n--- Library Menu ---")
    print("1. Display Books\n2. Borrow Book\n3. Return Book\n4. Exit")
    choice = input("Choose an option (1-4): ")

    if choice == '1':
        central_library.display_available_books()
    elif choice == '2':
        central_library.borrow_book(student.request_book())
    elif choice == '3':
        central_library.return_book(student.return_book())
    elif choice == '4':
        print("Exiting system...")
        break
    else:
        print("Invalid Choice!")

  
