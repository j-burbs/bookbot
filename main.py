import sys
from stats import count_words
from stats import char_count
from stats import get_report

def get_book_text(filepath):

    with open(filepath) as booktext:
        fulltext = booktext.read()
    return fulltext


def main():

    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    path_to_file = sys.argv[1]
    book = get_book_text(path_to_file)
    wordcount = count_words(book)
    characters = char_count(book)
    report = get_report(characters)
    
    print(f"============ BOOKBOT ============\nAnalyzing book found at {path_to_file}...\n----------- Word Count ----------\nFound {wordcount} total words\n--------- Character Count -------")
    for item in report:
       print(f"{item['char']}: {item['num']}") 
    print("============= END ===============")



main()

