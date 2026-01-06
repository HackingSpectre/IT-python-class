mode = input("Type 'e' to encode or 'd' to decode: ").lower()
text = input("Enter your message: ")
shift = int(input("Shift amount (number): "))


if mode == 'd':
    shift = -shift

result = ""

for ch in text:
    if ch.isalpha():  
        if ch.isupper():
            start = ord('A')
        else:
            start = ord('a')

    
        new_pos = (ord(ch) - start + shift) % 26
        result += chr(start + new_pos)
    else:
        result += ch

print("Result:", result)
