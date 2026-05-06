import string

file = open("On the rocks.txt", "r", encoding="utf-8")

text = file.read()

# punctuation remove
text = text.translate(str.maketrans('', '', string.punctuation))

words_list = text.split()

file.close()

search_word = input("Enter a word to search: ")

found = False

for word in words_list:
    if word.lower() == search_word.lower():
        found = True
        break

if found:
    print("Yes, it found in the story")
else:
    print("No, there is no match")
