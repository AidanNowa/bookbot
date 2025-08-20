from stats import get_word_count, get_book_text, get_char_count, dict_to_sorted_list, print_report
import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    #print(get_book_text("books/frankenstein.txt"))
    book_path = sys.argv[1] #ex: "books/frankenstein.txt"
    book = get_book_text(book_path)
    word_count = get_word_count(book)
    char_count = get_char_count(book)
    #print(char_count)
    sorted_list_of_chars = dict_to_sorted_list(char_count)
    print_report(book_path, word_count, sorted_list_of_chars)


main()
