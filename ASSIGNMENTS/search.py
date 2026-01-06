import os

folder = input("Folder containing text files: ")
keyword = input("Keyword to search for: ").lower()

if not os.path.isdir(folder):
    print("❗ That folder does not exist.")
    exit()

print(f"\nSearching for '{keyword}' in {folder}...\n")

for filename in os.listdir(folder):
    if filename.endswith(".txt"):
        path = os.path.join(folder, filename)
        with open(path, "r", encoding="utf-8") as f:
            for line_num, line in enumerate(f, start=1):
                if keyword in line.lower():
                    print(f"{filename} (line {line_num}): {line.strip()}")
