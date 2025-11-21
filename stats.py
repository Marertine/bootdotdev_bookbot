
def count_words(txtReview):
    return len(txtReview.split())

def count_letters(txtReview):
    dictLetters = {}

    for char in txtReview:
        lowered = char.lower()
    
        if lowered.isalpha():            
            if lowered in dictLetters:
                dictLetters[lowered] += 1
            else:
                dictLetters[lowered] = 1


    dictSorted = {}

    for letter in dictLetters:
        new_data = {"name": letter, "num": dictLetters[letter]}
        dictSorted.update(new_data)

    sorted_by_values = dict(sorted(dictLetters.items(), key=lambda item: item[1], reverse=True))
    return sorted_by_values


def sort_on(d):
    return d["num"]


def chars_dict_to_sorted_list(num_chars_dict):
    sorted_list = []
    for ch in num_chars_dict:
        sorted_list.append({"char": ch, "num": num_chars_dict[ch]})
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list

