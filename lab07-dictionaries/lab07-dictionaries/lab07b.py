import string
from operator import itemgetter

def openfiles(filename, scores_dict):
    file = open(filename, "r")
    next(file)

    for line in file:
        parts = line.split()
        name = parts[0]
        score = int(parts[1])
        if name in scores_dict:
            scores_dict[name] += score
        else:
            scores_dict[name] = score
    file.close()

def printresults(scores_dict):
    print("{:10s} {:10s}".format("Name", "Total"))
    for name in sorted(scores_dict.keys()):
        print("{:10s} {:10d}".format(name, scores_dict[name]))

def main():
    scores = {}
    openfiles("data1.txt", scores)
    openfiles("data2.txt", scores)
    printresults(scores)

main()
