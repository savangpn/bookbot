def get_book_text(filepath):
    with open(filepath, "r") as file:
        return file.read()

def main():
    book_text = get_book_text("books/frankenstein.txt")
    print(book_text)
    
    def get_word_count(book_text):
        words = book_text.split()
        return f"{len(words)} words found in the document"

    print(get_word_count(book_text))

main()

