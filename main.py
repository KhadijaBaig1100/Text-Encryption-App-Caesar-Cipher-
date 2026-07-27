def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            # Keep uppercase/lowercase intact
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start + shift) % 26 + start)
        else:
            result += char
    return result

def decrypt(text, shift):
    # Decryption is just shifting backwards
    return encrypt(text, -shift)

def main():
    print("=== Caesar Cipher Text Encryption Tool ===")
    print("1. Encrypt Text")
    print("2. Decrypt Text")
    
    choice = input("Select an option (1-2): ").strip()
    
    if choice in ["1", "2"]:
        text = input("Enter your message: ")
        try:
            shift = int(input("Enter shift key (e.g., 3): "))
        except ValueError:
            print("Error: Shift key must be a number!")
            return

        if choice == "1":
            encrypted = encrypt(text, shift)
            print(f"\nEncrypted Text: {encrypted}")
        else:
            decrypted = decrypt(text, shift)
            print(f"\nDecrypted Text: {decrypted}")
    else:
        print("Invalid choice!")

if __name__ == "__main__":
    main()