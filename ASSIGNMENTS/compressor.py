def rle_encode(text):
    if not text:
        return ""
    encoded = ""
    count = 1
    prev = text[0]

    for ch in text[1:]:
        if ch == prev:
            count += 1
        else:
            encoded += str(count) + prev
            prev = ch
            count = 1
    encoded += str(count) + prev
    return encoded


def rle_decode(encoded):
    decoded = ""
    count = ""
    for ch in encoded:
        if ch.isdigit():
            count += ch
        else:
            decoded += ch * int(count)
            count = ""
    return decoded



while True:
    print("\nRun-Length Encoding Tool")
    print("1. Encode text")
    print("2. Decode text")
    print("3. Exit")

    choice = input("Choose (1-3): ")

    if choice == "1":
        txt = input("Text to encode: ")
        print("Encoded:", rle_encode(txt))

    elif choice == "2":
        code = input("RLE code to decode: ")
        print("Decoded:", rle_decode(code))

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")
