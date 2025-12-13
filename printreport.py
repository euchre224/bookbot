def run_report(path_to_file, num_words, sort_dict):
    lendict = len(sort_dict)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path_to_file}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for i in sort_dict:
        if i["char"].isalpha():
            print(f"{i["char"]}: {i["num"]}")
    #for i in range(0,sort_dict):
#        if sort_dict[i]["char"].isalpha():
#            print(f"{sort_dict[i]["char"]}: {sort_dict[i]["num"]}")
    print("============= END ===============")