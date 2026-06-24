import json
import os
import random

class LibraryOrganizer:
    def __init__(self):
        self.books = []
        self.filename = "library.json"
        self.load_data()
    
    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    self.books = json.load(f)
                print(f"Loaded {len(self.books)} books")
            except:
                self.create_demo_data()
        else:
            self.create_demo_data()
    
    def save_data(self):
        with open(self.filename, 'w') as f:
            json.dump(self.books, f, indent=2)
        print("Data saved")
    
    def create_demo_data(self):
        titles = ["The Alchemist", "Rich Dad Poor Dad", "Atomic Habits", "The Secret", 
                 "Think and Grow Rich", "How to Win Friends", "The Power of Now", "Deep Work",
                 "The 7 Habits", "Attitude is Everything", "The Monk Who Sold His Ferrari", "The Art of War"]
        
        authors = ["Paulo Coelho", "Robert Kiyosaki", "James Clear", "Rhonda Byrne",
                  "Napoleon Hill", "Dale Carnegie", "Eckhart Tolle", "Cal Newport",
                  "Stephen Covey", "Jeff Keller", "Robin Sharma", "Sun Tzu"]
        
        genres = ["Fiction", "Finance", "Self-Help", "Philosophy", "Business", "Psychology"]
        
        self.books = []
        for i in range(1, 13):
            book = {
                'id': f"B{str(i).zfill(3)}",
                'title': random.choice(titles),
                'author': random.choice(authors),
                'year': random.randint(1990, 2024),
                'genre': random.choice(genres)
            }
            self.books.append(book)
        
        self.save_data()
        print(f"Created {len(self.books)} demo books")
    
    def bubble_sort(self, key, reverse=False):
        n = len(self.books)
        comparisons = 0
        swaps = 0
        
        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                comparisons += 1
                if reverse:
                    if self.books[j][key] < self.books[j + 1][key]:
                        self.books[j], self.books[j + 1] = self.books[j + 1], self.books[j]
                        swapped = True
                        swaps += 1
                else:
                    if self.books[j][key] > self.books[j + 1][key]:
                        self.books[j], self.books[j + 1] = self.books[j + 1], self.books[j]
                        swapped = True
                        swaps += 1
            
            if not swapped:
                break
        
        print(f"Sort completed: {comparisons} comparisons, {swaps} swaps")
        return comparisons, swaps
    
    def display_books(self):
        if not self.books:
            print("\nNo books found")
            return
        
        print("\n" + "="*70)
        print(f"{'ID':<8} {'Title':<25} {'Author':<20} {'Year':<8} {'Genre':<12}")
        print("="*70)
        for b in self.books:
            print(f"{b['id']:<8} {b['title'][:24]:<25} {b['author'][:19]:<20} {b['year']:<8} {b['genre']:<12}")
        print(f"\nTotal: {len(self.books)} books")
    
    def add_book(self):
        print("\nADD BOOK")
        
        if self.books:
            max_id = int(max(b['id'][1:] for b in self.books))
            new_id = f"B{str(max_id + 1).zfill(3)}"
        else:
            new_id = "B001"
        
        title = input("Book Title: ").strip()
        if not title:
            print("Title required")
            return
        
        author = input("Author Name: ").strip()
        if not author:
            print("Author required")
            return
        
        try:
            year = int(input("Publication Year: "))
            if year < 1500 or year > 2025:
                print("Invalid year")
                return
        except:
            print("Year must be a number")
            return
        
        genre = input("Genre: ").strip()
        if not genre:
            print("Genre required")
            return
        
        book = {
            'id': new_id,
            'title': title,
            'author': author,
            'year': year,
            'genre': genre
        }
        
        self.books.append(book)
        self.save_data()
        print(f"Book {new_id} added successfully!")
    
    def update_book(self):
        if not self.books:
            print("\nNo books to update")
            return
        
        bid = input("\nEnter Book ID to update: ").strip().upper()
        book = None
        for b in self.books:
            if b['id'] == bid:
                book = b
                break
        
        if not book:
            print(f"Book {bid} not found")
            return
        
        print(f"\nCurrent: {book['title']} by {book['author']} ({book['year']})")
        print("Press Enter to keep current value")
        
        title = input(f"New Title ({book['title']}): ").strip()
        if title:
            book['title'] = title
        
        author = input(f"New Author ({book['author']}): ").strip()
        if author:
            book['author'] = author
        
        year = input(f"New Year ({book['year']}): ").strip()
        if year:
            try:
                book['year'] = int(year)
            except:
                print("Invalid year, keeping old value")
        
        genre = input(f"New Genre ({book['genre']}): ").strip()
        if genre:
            book['genre'] = genre
        
        self.save_data()
        print("Book updated successfully!")
    
    def delete_book(self):
        if not self.books:
            print("\nNo books to delete")
            return
        
        bid = input("\nEnter Book ID to delete: ").strip().upper()
        book = None
        for b in self.books:
            if b['id'] == bid:
                book = b
                break
        
        if not book:
            print(f"Book {bid} not found")
            return
        
        print(f"\nAre you sure you want to delete: {book['title']}?")
        confirm = input("Type 'yes' to confirm: ").strip().lower()
        
        if confirm == 'yes':
            self.books.remove(book)
            self.save_data()
            print(f"Book {bid} deleted")
        else:
            print("Deletion cancelled")
    
    def sort_by_title(self):
        if not self.books:
            print("No books to sort")
            return
        
        choice = input("Sort A-Z (1) or Z-A (2): ").strip()
        reverse = choice == '2'
        self.bubble_sort('title', reverse)
        self.display_books()
    
    def sort_by_author(self):
        if not self.books:
            print("No books to sort")
            return
        
        choice = input("Sort A-Z (1) or Z-A (2): ").strip()
        reverse = choice == '2'
        self.bubble_sort('author', reverse)
        self.display_books()
    
    def sort_by_year(self):
        if not self.books:
            print("No books to sort")
            return
        
        choice = input("Sort oldest first (1) or newest first (2): ").strip()
        reverse = choice == '2'
        self.bubble_sort('year', reverse)
        self.display_books()
    
    def search_books(self):
        if not self.books:
            print("\nNo books to search")
            return
        
        print("\nSEARCH OPTIONS")
        print("1. Search by Title")
        print("2. Search by Author")
        print("3. Search by Genre")
        
        choice = input("Enter choice (1-3): ").strip()
        
        if choice == '1':
            keyword = input("Enter title keyword: ").strip().lower()
            results = [b for b in self.books if keyword in b['title'].lower()]
        elif choice == '2':
            keyword = input("Enter author name: ").strip().lower()
            results = [b for b in self.books if keyword in b['author'].lower()]
        elif choice == '3':
            keyword = input("Enter genre: ").strip().lower()
            results = [b for b in self.books if keyword in b['genre'].lower()]
        else:
            print("Invalid choice")
            return
        
        if results:
            print(f"\nFound {len(results)} book(s):")
            print("="*70)
            print(f"{'ID':<8} {'Title':<25} {'Author':<20} {'Year':<8} {'Genre':<12}")
            print("="*70)
            for b in results:
                print(f"{b['id']:<8} {b['title'][:24]:<25} {b['author'][:19]:<20} {b['year']:<8} {b['genre']:<12}")
        else:
            print(f"\nNo books found matching '{keyword}'")

def main():
    system = LibraryOrganizer()
    
    while True:
        print("\n" + "="*60)
        print("LIBRARY BOOK ORGANIZER")
        print("="*60)
        print("1. View All Books")
        print("2. Add Book")
        print("3. Update Book")
        print("4. Delete Book")
        print("5. Sort by Title (Bubble Sort)")
        print("6. Sort by Author (Bubble Sort)")
        print("7. Sort by Year (Bubble Sort)")
        print("8. Search Books")
        print("9. Exit")
        print("="*60)
        
        choice = input("Enter choice (1-9): ").strip()
        
        if choice == '1':
            system.display_books()
        elif choice == '2':
            system.add_book()
        elif choice == '3':
            system.update_book()
        elif choice == '4':
            system.delete_book()
        elif choice == '5':
            system.sort_by_title()
        elif choice == '6':
            system.sort_by_author()
        elif choice == '7':
            system.sort_by_year()
        elif choice == '8':
            system.search_books()
        elif choice == '9':
            print("\nGoodbye!")
            system.save_data()
            break
        else:
            print("Invalid choice! Please enter 1-9")

if __name__ == "__main__":
    main()