
import sqlite3

DATABASE_PATH = "database/literary_fingerprint.db"

def init_db():
    """
    Initialize the database with the required tables.
    """
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            gutenberg_id INTEGER UNIQUE,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            file_path TEXT,
            word_count INTEGER
        )
    ''')
    conn.commit()
    conn.close()

def save_to_database(collected_books_metadata):
    """
    Given a list of collected books metadata and file paths,
    save them into the SQL database.
    """

    print(f"Saving {len(collected_books_metadata)} books to the database...")

    # Connect to database
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    for book in collected_books_metadata:
        cursor.execute('''
            INSERT INTO books (gutenberg_id, title, author, file_path, word_count)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            book.get('gutenberg_id'),
            book.get('title'),
            book.get('author'),
            book.get('file_path'),
            book.get('word_count')
        ))
    conn.commit()
    conn.close()    

    print("All books have been saved to the database.")


