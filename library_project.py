import json 
import csv 


def add_book(): #function which allows a user to enter a new book entry
    title=input("Enter title: ")
    author=input("Enter author: ")
    genre=input("Enter genre: ")
    
    while True: #error handling to check if year is a number and 4 digits long
        year=input("Enter year: ")    
            
        if year.isdigit() and len(year) == 4:
            year=int(year)
            break
        else:
            print("Invalid entry. Enter year as 4 digit number.")
            
    while True: #checks if price is a digit and converts to float 
        price=input("Enter price: ")
        
        try:
            price=float(price)
            break
        except ValueError:
            print("Enter a valid price.")
    try: #opening the books file as a json file. if file is not found, creates a new list 
        with open("books.json", "r") as file:
            books = json.load(file)    
    except FileNotFoundError:
        books = []
        
                    
    newbook = {
        "title": title,
        "author": author,
        "genre": genre,
        "year": year,
        "price": price
    } #the new book entry as a dictionary
    
    books.append(newbook) #adds the new entry to the list of books
    
    try:
        with open("books.json", "w") as file: 
            json.dump(books, file, indent=4) #updating the json file with the new entry
    except FileNotFoundError: #shows error if file not found
        print("Error: File Not Found.")        
        
    print("New book added successfully!")
    
        
   
        
    
        
def book_search(): #function for searching books by title
    run = "y"
    
    while run == "y":
        title=input("Enter title to search: ").lower().strip()
        
        try:
            with open("books.json", "r") as file:
                books = json.load(file)
                found = False
                for item in books: #loops through the books in the file to check if users entry is found
                    if title == item["title"].lower().strip(): 
                        print(item)
                        found = True
                if not found:
                    print(f"{title} not found")   
        except FileNotFoundError:
            print("Error: File Not Found.")
                        
        run=input("Search again? y/n: ").lower().strip() #gives user option to search again
        if run == "n":
            break
        if not run in ("y", "n"):
            run=input("Please enter y or n: ")


def sort_books(): #function to sort books alphabetically
    
    try:
        with open("books.json", "r") as file: 
            books = json.load(file) 
            alphabetical = sorted(books, key=lambda x: x["title"].lower()) #lambda function which sorts the books alphabetically by title, compares each entry
        print(alphabetical)    
    
    except FileNotFoundError:
        print("Error: File Not Found.")                 
                    
def oldest_book(): #finds the oldest book in the file
    try:
        with open("books.json", "r") as file:
            books = json.load(file)
            oldest = min(books, key=lambda x: x["year"]) #sorts books by smallest year number
        print(oldest)    
    except FileNotFoundError:
        print("Error: File Not Found.")    

def newest_book(): #finds the newest book in the file
    try:
        with open("books.json", "r") as file: 
            books = json.load(file)
            newest = max(books, key=lambda x: x["year"])  #sorts books by largest year number
        print(newest)    
    except FileNotFoundError:
        print("Error: File Not Found.")    
            
def export_titles(): #exports book titles into csv file
    titles = [] #empty list to fill with titles
    try:
        with open("books.json", "r") as file: 
            books = json.load(file)
            for item in books: #loops over each book and adds title to the empty list
                titles.append(item["title"])
    except FileNotFoundError:
        print("Error: File Not Found.")  
        
    with open("titles.csv", "w") as file: #creates new csv file 
        writer = csv.writer(file)
        for title in titles: #loops through list and writes each title as a new row
            writer.writerow([title])
    print("CSV file created successfully!")   

              

def export_years():
    years = [] #empty list for years
    
    try:
        with open("books.json", "r") as file:
            books = json.load(file)
            for item in books: #loops over each book and adds year to the empty list
                years.append(item["year"])
    except FileNotFoundError:
        print("Error: File Not Found.")
        
    with open("years.csv", "w") as file: 
        writer = csv.writer(file)        
        for year in years: 
            writer.writerow([year]) #loops through list and writes each year as a new row
    print("CSV file created successfully!")      

            
def count_authors(): #function that counts books by author
    run = "y"
    
    while run == "y":
        author = input("Enter author name to search: ").lower().strip()   
        
        count = 0 
        
        try:
            with open("books.json", "r") as file:
                books = json.load(file)
                for item in books: #loops over each book to check for author, increases count by 1 if author matches search term
                    if author in item["author"].lower().strip():
                        count = count + 1 
                print(f"{author} found {count} times in the library.")
                    
        except FileNotFoundError:
            print("Error: File Not Found.")    
        
        count = 0 #resets count for next search        
            
        run = input("Search again? y/n: ").lower().strip()
    
        while not run in ("y", "n"):
            run = input("Invalid entry. Search again? y/n: ").lower().strip()
    
        if run == "n":
            break                

def menu():
    
    run = True
    
    while run:
        print("Book Management Menu")
        print("1. Add new book")
        print("2. Search book by title")
        print("3. Sort books alphabetically")
        print("4. Show oldest book")
        print("5. Show newest book")
        print("6. Export titles as CSV file")
        print("7. Export years as CSV file")
        print("8. Count books by author")
        print("9. Exit")
        
        option=input("Enter option: ").strip()
        
        while not option in ("1", "2", "3", "4", "5", "6", "7", "8", "9"): #checks that user input is a valid menu option
            option=input("Enter a valid option: ")
        
        if option == "1":
            add_book()
        elif option == "2":
            book_search()
        elif option == "3":
            sort_books()
        elif option == "4":
            oldest_book()   
        elif option == "5":
            newest_book()            
        elif option == "6":
            export_titles() 
        elif option == "7":
            export_years()
        elif option == "8":
            count_authors()
        else:
            print("Goodbye!")
            run = False
            break
        
        
menu()            
            
                                 
            
        
        
        