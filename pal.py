# palindrome.py
# Program to check whether a string is a palindrome
import sys

def check_palindrome(text):
    """Check if the given text is a palindrome."""
    clean_text = text.lower().replace(" ", "")
    return clean_text == clean_text[::-1]

if __name__ == "__main__":
    print("=== Palindrome Checker ===")
    try:
        if len(sys.argv) == 2:
            # Case 1: Argument passed (for Jenkins or CLI)
            text = sys.argv[1]
        else:
            # Case 2: No argument passed (console use)
            text = input("Enter a word or sentence: ")

        print("\n-- Input Text --")
        print("Text:", text)

        if check_palindrome(text):
            print(f"\nResult: '{text}' is a palindrome!")
        else:
            print(f"\nResult: '{text}' is NOT a palindrome.")

    except Exception as e:
        print("An error occurred:", e)