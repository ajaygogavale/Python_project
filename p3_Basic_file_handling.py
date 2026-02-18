# Basic File Handling Example

def find_and_replace(file_name, old_word, new_word):
    try:
        # Step 1: Open file for reading
        with open(file_name, "r") as file:
            data = file.read()

        # Step 2: Replace word
        modified_data = data.replace(old_word, new_word)

        # Step 3: Write back to the same file
        with open(file_name, "w") as file:
            file.write(modified_data)

        print(f"✅ Successfully replaced '{old_word}' with '{new_word}' in {file_name}")

        print("\n--- Updated File Content ---")
        print(modified_data)

    except FileNotFoundError:
        print(f" Error: The file '{file_name}' does not exist.")
    except PermissionError:
        print(f" Error: You don’t have permission to read/write '{file_name}'.")
    except Exception as e:
        print(f" An unexpected error occurred: {e}")


# --- Program Run ---
file_name = input("Enter the file name: ")
old_word = input("Enter the word to find: ")
new_word = input("Enter the word to replace with: ")

find_and_replace(file_name, old_word, new_word)
