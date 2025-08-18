from stats import count_words, count_chars, sort_count
import sys


def get_book_text(book_path):
    book_string = ""
    with open(book_path) as book:
        book_string = book.read()
        return book_string


def main():
    if sys.argv.__len__() != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    print(book_path)
    count_chars(get_book_text(book_path))
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at books/frankenstein.txt...")
    print(f"----------- Word Count ----------")
    print(f"Found {count_words(get_book_text("books/frankenstein.txt"))} total words")
    print("--------- Character Count -------")
    sorted_list = sort_count(count_chars(get_book_text(book_path)))
    for item in sorted_list:
        print(f"{item['char']}: {item['num']}")


main()
