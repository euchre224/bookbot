def num_counter(file_contents):
    listsplit = []
    listsplit = file_contents.split()
    num_words = len(listsplit)
    return num_words

def char_counter_dict_gen(file_contents):
    lowercase = file_contents.lower()
    text_length = len(file_contents)
    char_set = set()
    char_dict = {}
    for i in range(0,text_length):
        char_set.add(lowercase[i])
    #set_len = len(char_set)
    for i in char_set:
        counter = 0
        for j in range(0,text_length):
            if lowercase[j] == i:
                counter += 1
        char_dict[i] = counter
    return char_dict

def sort_dict(char_dict):
    sortlist = []
    for i in char_dict:
        sortlist.append({"char": i, "num": char_dict[i]})
    sortlist.sort(reverse=True, key=sort_on)
    return sortlist
    
def sort_on(list):
    return list["num"]