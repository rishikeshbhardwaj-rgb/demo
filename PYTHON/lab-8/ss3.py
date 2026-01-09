sentence = input("Enter a sentence: ")
word = input("Enter a word: ")
count = sentence.count(word)
if word in sentence:
    print("Word found", count, "times")
else:
    print("Word not found")
