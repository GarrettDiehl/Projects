import string
from operator import itemgetter


def add_word(word_map, word):
    # check if the word is in the dictionary, if not then then the key word and initialize it count to 0
    if word not in word_map:
        word_map[word] = 0

    # incrementing the count by 1
    word_map[word] += 1


def build_map(in_file, word_map):
    for line in in_file:

        # seperating the line by space and get the list of words
        word_list = line.split()

        for word in word_list:
            # removes spaces punctuation etc to clean the sting so it can be sorted
            word = word.strip().strip(string.punctuation)
            word = word.lower()
            add_word(word_map, word)


def display_map(word_map):
    # creating a list of tuple from dictionary by sorting items in increasing order by the values
    freq_list = sorted(word_map.items(), key=itemgetter(0))
    freq_list = sorted(word_map.items(), key=itemgetter(1), reverse=True)

    print("\n{:15s}{:5s}".format("Word", "Count"))
    print("-" * 20)
    for item in freq_list:
        print("{:15s}{:>5d}".format(item[0], item[1]))


def open_file():
    file_exists = False

    while not file_exists:
        try:
            file_name = input(":~Enter file name ~:")
            fp = open(file_name, "r")
            return fp

        except FileNotFoundError:
            print("\n*** unable to open file ***\n")


def main():
    word_map = {}
    in_file = open_file()
    print()
    build_map(in_file, word_map)
    display_map(word_map)
    in_file.close()


if __name__ == "__main__":
    main()
