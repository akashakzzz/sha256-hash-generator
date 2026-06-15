import hashlib
import os

def generate_text_hash():
    text = input("\nEnter text: ")
    hash_value = hashlib.sha256(text.encode()).hexdigest()

    print("\nSHA256 Hash:")
    print(hash_value)

def generate_file_hash():
    file_path = input("\nEnter file path: ")

    if not os.path.exists(file_path):
        print("File not found!")
        return

    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            while chunk := file.read(4096):
                sha256.update(chunk)

        print("\nSHA256 Hash:")
        print(sha256.hexdigest())

    except Exception as e:
        print(f"Error: {e}")

def main():
    while True:
        print("\n===== SHA256 HASH GENERATOR =====")
        print("1. Generate Hash for Text")
        print("2. Generate Hash for File")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            generate_text_hash()

        elif choice == "2":
            generate_file_hash()

        elif choice == "3":
            print("Thank you for using SHA256 Hash Generator!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()