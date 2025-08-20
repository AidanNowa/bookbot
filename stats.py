def get_book_text(filepath):
    with open(filepath) as f:
        content = f.read()
    return content

def get_word_count(book):
    count = len(book.split())
    #print(f"Found {count} total words")
    return count
    

def get_char_count(book):
    '''
    dictionarity of string -> int of the number of times each char appears in a book
    '''
    char_count = {}
    for char in book:
        val = char.lower()
        if val not in char_count:
            char_count[val] = 1
        else:
            char_count[val] += 1
    return char_count

def dict_to_sorted_list(items):
    return [(item, items[item]) for item in sorted(items, key=items.get, reverse=True)]

def print_report(book, count, sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book}...")
    print("----------- Word Count ----------")
    print(f"Found {count} total words")
    print("--------- Character Count -------")
    for k, v in sorted_list:
        print(f"{k}: {v}")
    print("============= END ===============")
    
