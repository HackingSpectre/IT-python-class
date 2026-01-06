from collections import Counter

filename = input("Enter the path to your log file: ")


with open(filename, "r", encoding="utf-8") as f:
    lines = f.readlines()

levels = ["ERROR", "WARNING", "INFO"]

counts = Counter()

for line in lines:
    for level in levels:
        if level in line:
            counts[level] += 1

print("\n Summary ")
for level in levels:
    print(f"{level}: {counts[level]}")
