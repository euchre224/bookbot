import sys
from stats import num_counter, char_counter_dict_gen, sort_dict
from printreport import run_report

def main():
    
    path_to_file = sys.argv[1]
    #path_to_file = "./books/frankenstein.txt"
    book_text = get_book_text(path_to_file)
    num_words = num_counter(book_text)
    #print(f"Found {num_words} total words")
    char_counter_dict = char_counter_dict_gen(book_text)
    #print(char_counter_dict)
    sorted_dict = sort_dict(char_counter_dict)
    #print(sorted_dict)
    run_report(path_to_file, num_words, sorted_dict)



def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

main()
