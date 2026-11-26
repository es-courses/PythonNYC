# Open a text file, document.txt, and count:
# Number of words
# Number of characters
# How many times each character appears

file = open('week08-more-exercises/document.txt')
lines = file.readlines()

words = 0
letters = 0
counters = {}


for line in lines:
    line = line.strip()
    letters += len(line)
    line_words = line.split(' ')
    words += len(line_words)
    for word in line_words:
        word = word.lower()
        for letter in word:
            if letter in counters:
                counters[letter] += 1
            else:
                counters[letter] = 1

print(f"Letters: {letters}")
print(f"Words: {words}")

for key in counters:
    print(f"{key}: {counters[key]}")