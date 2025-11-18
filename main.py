"""
Literary Fingerprint - Main CLI Interface

This is the entry point for the application. Users interact with this
to generate word portraits for classic authors.
"""
from src.book_collector import search_books_by_author, collect_books
from src.db_manager import init_db, save_to_database
def main():
    # Initialize the SQL database    
    init_db()

    # Welcome message
    print("Welcome to Literary Fingerprint!")

    # Collect author name from user
    author_name = "Ernest Hemingway"  # Placeholder for user input
    #author_name = input("Enter the author's name: ")
    
    # Search for books by the author
    books = search_books_by_author(author_name)
    book_ids = [book['id'] for book in books]
    print(f"Found {len(book_ids)} books for author '{author_name}'.")
    collected_books_metadata = collect_books(book_ids)
    save_to_database(collected_books_metadata)
        

        
    





if __name__ == "__main__":
    main()