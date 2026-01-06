from collections import Counter
import re

filename = input("Enter the path to a text file: ")

with open(filename, "r", encoding="utf-8") as f:
    text = f.read().lower()


words = re.findall(r"[a-z']+", text)   

counts = Counter(words)

print("\nTop 10 words:")
for word, freq in counts.most_common(10):
    print(f"{word}: {freq}")
