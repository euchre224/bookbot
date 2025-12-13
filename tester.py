import sys
def main():
    testlist = []
    diction = {"p": 3, "r": 1, "l": 47}
    dictlen = len(diction)
    counter = 0
    for i in diction:
        testlist.append({"char": i, "num": diction[i]})
    print(testlist)
    print(sys.argv)
main()