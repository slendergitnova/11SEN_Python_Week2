word = input("What's the word? ")
while word == '':
    word = input("Please enter a word: ")
letters = len(word)
print(f"{word} has {letters} characters.")
