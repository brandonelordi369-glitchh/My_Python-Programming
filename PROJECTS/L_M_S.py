# Write a class Library with number of books and books as instance variables.
# Write a program to create a library from this class and show how you can print all books,
# and a book and get the number of books using different methods.
# Show that your program doesn't persist the books after the program is stopped!


class Library:
    def __init__(self, books):
        self.books = books
    
    def showallBooks(self):
        # print(f"List of all the books are as following :-\n{i for i in self.books}")
        print(f"List of all the books are as following :-\n")
        for i in self.books:
            print(i)
    
    def noofbooks(self):
        print(f"Total Books:~ {len(self.books)}")
    
    def addBooks(self, books):
        self.books.extend(books)
        print("\n/*Added Books successfully.*/\n")

    
    # def addBooks(self):
    #     y = True
        
    #     while y:
    #         get = input("Do you want to add some books? [y/n]: ")
    #         if get == "y":
    #             thenadd = input("Enter the Books. Please do mention the title:~ \n").split(", ")
    #             self.books.extend(thenadd)
    #         chk = input("Do you want to add more books? [y/n]: ")
    #         if chk != y:
    #             print(f"List of all the books are as following :-\n")
    #             for i in self.books:
    #                 print(i)
    #             break
    # NOTE:- https://claude.ai/share/5e9d4fcf-ab4c-4cc8-a42f-ee93e2fbd3cc



s = Library(
    [
        "DC Kingdom Come",
        "All Star Superman",
        "The Batman",
        "The Lone Knight",
        "Time Runs Back",
        "Legend Of Atlantis",
        "The One Last Martian",
        "Superman Legacy",
        "The Lanterns",
        "War in OA",
        "Justice League: New Frontier",
        "DC Trinity War",
        "DC Blackest Night",
        "The Darkseid War"
    ]
)

s.showallBooks()
print()
s.noofbooks()

# s.addBooks()

s.addBooks(
    [
        "Your Friendly Neighbourhood SpiderMan",
        "I am a Rider",
        "Marvel Secret Wars",
        "The Beyonder"
    ]
)

s.showallBooks()
print()
s.noofbooks()
