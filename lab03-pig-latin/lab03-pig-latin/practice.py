VOWELS = "aeiou"
word = input(":~Enter a word ('quit' to quit)~:").lower()

while word != "quit":
    if word == "":
        print("Cant print an empty string, try again")
    if len(word)==1:
        if word in VOWELS:
            print(word+"ay")
        else:
            print(word+"way")
    elif word[0] in VOWELS:
        print(word+"way")
    else:
        for i, letters in enumerate(word):
            if letters in VOWELS:
                latin = word[:i]
                pig = word[i:]
                print(pig+latin+"ay")
            else:
                print(word+"ay")

    word = input(":~Enter a word ('quit' to quit)~:").lower()
