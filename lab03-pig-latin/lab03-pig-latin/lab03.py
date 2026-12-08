VOWELS = "aeiou"
word = input(":~Enter a word ('quit' to quit)~:").lower()

while word != "quit":
    if word == "":
        print("Can't convert an empty string. Try again.")
        word = input(":~Enter a word ('quit' to quit)~").lower()
    if len(word) == 1:
        if word in VOWELS:
            print(word + "way")

        else:
            print(word + "ay")

    elif word[0] in VOWELS:
        print(word + "way")
    else:
        for i, ch in enumerate(word):
            if ch in VOWELS:
                latin = word[:i]
                pig = word[i:]
                print(pig + latin + "ay")
                break
        else:
            print(word + "ay")

    word = input(":~Enter a word ('quit' to quit)~:").lower()




