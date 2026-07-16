books=input("Enter initial books:").split()
def show_menu():
    print("="*15+" LIBRARY "+"="*15)
    print("1.Add Book")
    print("2.Insert Book")
    print("3.Remove Book")
    print("4.Search Book")
    print("5.Sort Books")
    print("6.Reverse Books")
    print("7.Display Books")
    print("8.Exit")
def add_book():
    book = input("Enter book name: ").strip().title()
    if book in books:
        print("Book already exists")
    else:
        books.append(book)
        print(f"{book} added successfully.")
def insert_book():
    i = int(input("Enter Position: "))
    a = input("Enter book name: ")
    books.insert(i-1,a)
    print("Book Inserted Successfully.")
def remove_book():
    a = input("Enter book name: ")
    if a in books:
        books.remove(a)
        print("Book Removed Successfully.")
    else:
        print("Book Not Found.")
def search_book():
    a = input("Enter book name: ")

    if a in books:
        print("Book Found.")
    else:
        print("Book Not Found.")
def sort_books():
    books.sort()
    print("Books Sorted Successfully.")
def reverse_books():
    books.reverse()
    print("Book Reversed Successfully.")
def display_books():
    print("\nBooks Available")
    for i in range(len(books)):
        print(f"{i+1}. {books[i]}")
print("="*45)
print("WELCOME TO LIBRARY MANAGEMENT SYSTEM")
print("="*45)
while True:
    show_menu()
    choice=int(input())
    if choice==1:
        add_book()
    elif choice==2:
        insert_book()
    elif choice==3:
        remove_book()
    elif choice==4:
        search_book()
    elif choice==5:
        sort_books()
    elif choice==6:
        reverse_books()
    elif choice==7:
        display_books()
    elif choice==8:
        print("Thank You For Using Library Management System.")
        break
    else:
        print("Invalid Choice.Please Enter a Number Between 1 nd 8.")

       