def caesar_cipher(text, shift, mode):
    result = ""

    if mode.lower() == "decrypt":
        shift = -shift

    for char in text:
        if char.isalpha():
            
            offset = ord('A') if char.isupper() else ord('a')

            new_char = chr((ord(char) - offset + shift) % 26 + offset)
            result += new_char
        else:
            # Keep spaces, numbers, and symbols unchanged
            result += char

    return result

message = input("Enter your message: ")
shift = int(input("Enter shift value: "))
choice = input("Type 'encrypt' or 'decrypt': ")

output = caesar_cipher(message, shift, choice)
print(f"\nResult: {output}")