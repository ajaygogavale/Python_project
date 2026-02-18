from collections import Counter

# Step 1: Open and read file
try:
    with open("E:\core python\opencv\python_basics\sample.txt", "r", encoding="utf-8") as f:
        text = f.read()
except FileNotFoundError:
    print("File not found. Please make sure 'sample.txt' exists in the same folder.")
    exit()

# Step 2: Count lines, words, characters
lines = text.splitlines()
line_count = len(lines)

word_list = text.split()
word_count = len(word_list)

char_count = len(text)

# Step 3: Word frequency
words_cleaned = [word.strip(".,!?;:()[]{}\"'").lower() for word in word_list]
frequency = Counter(words_cleaned)

# Step 4: Show results
print("\n--- File Analysis ---")
print(f"Lines: {line_count}")
print(f"Words: {word_count}")
print(f"Characters: {char_count}")

print("\n--- Top 10 Most Common Words ---")
for word, count in frequency.most_common(10):
    print(f"{word}: {count}")
