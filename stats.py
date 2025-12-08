def count_words(document):
    count = 0
    words = document.split()
  
    for word in words:
        count += 1
    return count

def char_count(document):
    new_doc = document.lower()
    char_dict = {}

    for char in new_doc:
        if char in char_dict:
            char_dict[char] += 1
        
        else: 
            char_dict[char] = 1
    return char_dict

# Report functions

def sort_on(item):
    return item["num"]


def get_report(char_dict_unsorted):
    dict_list = []  # becomes a list of DICTIONARIES

    for char, count in char_dict_unsorted.items():
        if char.isalpha():
            dict_list.append({"char": char, "num": count}) # adding a DICTIONARY to each LIST key

    dict_list.sort(reverse=True, key=sort_on) # uses helper function to sort each DICTIONARY in the LIST by "num" key

    return dict_list