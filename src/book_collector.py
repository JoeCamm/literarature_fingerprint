"""
Collect books module: This module is responsible for gathering and organizing data for 
books using the Gutenberg API. It includes functions to fetch book metadata, download
the .txt files, and store them in a structured format.
"""

import requests

# Constants
GUTENBERG_API_URL = "http://gutendex.com/books/"
DOWNLOAD_DIR = "books/"

# Search for books by title or author
def search_books_by_author(query, max_results=5):
    response = requests.get(GUTENBERG_API_URL, params={"search": query})
    if response.status_code == 200:
        print(f"Search successful for query: {query}\n")
        data = response.json()  
    
    # Select top 10 results
    books = data['results'][:max_results]
    return books
    

# Get book metadata from Gutenberg API
def fetch_book_metadata(book_id):
    """Fetch metadata for a specific book by its ID. We will return the following structure:
        'gutenberg_id': 74,
        'title': 'The Adventures of Tom Sawyer',
        'author': 'Mark Twain',
        'file_path': 'books/74_Mark_Twain_Tom_Sawyer.txt',
        'word_count': 71234"""
    
    response = requests.get(f"{GUTENBERG_API_URL}{book_id}/")
    if response.status_code == 200:
        data = response.json()
        metadata = {
            'gutenberg_id': data['id'],
            'title': data['title'],
            'author': ', '.join([author['name'] for author in data['authors']]),
            'file_path': f"{DOWNLOAD_DIR}{data['id']}_{data['title'].replace(' ', '_')}.txt",
            'word_count': None  # Placeholder, to be filled after downloading and processing the text
        }
        return metadata
    else :
        return None
        
    
#TODO: Improve the cleaning function to better handle edge cases
# Clean the header and footers from the book text
def clean_book_text(text):
    start_markers = [
    "*** START OF THE PROJECT GUTENBERG EBOOK",
    "*** START OF THIS PROJECT GUTENBERG EBOOK"]

    end_markers = [
    "*** END OF THE PROJECT GUTENBERG EBOOK",
    "*** END OF THIS PROJECT GUTENBERG EBOOK"]

    for start_marker in start_markers:
        if text.find(start_marker) != -1:
            start_index = text.find(start_marker)
            break

    for end_marker in end_markers:
        if text.find(end_marker) != -1:
            end_index = text.find(end_marker)
            break

    if start_index != -1 and end_index != -1:
        cleaned_text = text[start_index + len(start_marker):end_index].strip()
        return cleaned_text
    else:
        return text  # Return original text if markers not found

# Main function to collect books
def collect_books(book_ids):
    """
    Given a list of book IDs, fetch metadata, download the text files,
    clean them, and then return the metadata and file paths. This will later be used
    to add into a SQL database.
    """
    collected_books = []
    for book_id in book_ids:
        # 1. Fetch metadata
        book_metadata = fetch_book_metadata(book_id)
        if book_metadata:
            # Download the book text
            response = requests.get(f"http://www.gutenberg.org/files/{book_id}/{book_id}-0.txt")
            if response.status_code == 200:
                text_cleaned = clean_book_text(response.text)
                with open(book_metadata['file_path'], 'w', encoding='utf-8') as f:
                    f.write(text_cleaned)
                print(f"Downloaded and saved book: {book_metadata['title']}")
                book_metadata['word_count'] = len(text_cleaned.split())  
            else:
                print(f"Failed to download book: {book_metadata['title']}")  
            collected_books.append(book_metadata)
        else:
            print(f"Failed to fetch metadata for book ID: {book_id}") 

    return collected_books