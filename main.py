import sys


from stats import (count_words, 
                   count_letters)


def get_book_text(strFilepath):
    with open(strFilepath) as file:
        file_contents = file.read()
        return file_contents



def main():    
    #bookfile = "books/frankenstein.txt"
    
    #Test the number of items passed in
    if len(sys.argv) == 2:
        # correct
        bookfile = sys.argv[1]
    else:
        # incorrect parameters
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    
    dictLettersOut = {}
    num_words = count_words(get_book_text(bookfile))
    dictLettersOut = count_letters(get_book_text(bookfile))
    


    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {bookfile}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for letter in dictLettersOut:
        letter_count = dictLettersOut[letter]
        print(f"{letter}: {letter_count}")
        

main()