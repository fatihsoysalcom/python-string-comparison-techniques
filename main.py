import difflib

def demonstrate_text_comparison():
    print("--- Python Text Comparison Examples ---")
    print("This script demonstrates various ways to compare strings in Python.\n")

    # Example strings
    text1 = "Python Programlama"
    text2 = "python programlama"
    text3 = "  Python Programlama  " # Contains leading/trailing spaces
    text4 = "Python"
    text5 = "Pyhton Programlama"   # Contains a typo for fuzzy matching
    text6 = "Merhaba Dünya"

    print(f"Original strings:")
    print(f"  text1: '{text1}'")
    print(f"  text2: '{text2}'")
    print(f"  text3: '{text3}' (with leading/trailing spaces)")
    print(f"  text4: '{text4}'")
    print(f"  text5: '{text5}' (with a typo)")
    print(f"  text6: '{text6}'\n")

    # 1. Exact Comparison (Case-sensitive)
    print("1. Exact Comparison (Case-sensitive):")
    # The '==' operator performs a case-sensitive, exact match.
    print(f"  '{text1}' == '{text2}'? {text1 == text2}") # Expected: False (due to case)
    print(f"  '{text1}' == '{text1}'? {text1 == text1}") # Expected: True
    print(f"  '{text1}' == '{text3}'? {text1 == text3}\n") # Expected: False (due to spaces)

    # 2. Case-Insensitive Comparison
    print("2. Case-Insensitive Comparison (using .lower()):")
    # Convert both strings to lowercase (or uppercase) before comparing.
    print(f"  '{text1}' (lower) == '{text2}' (lower)? {text1.lower() == text2.lower()}") # Expected: True
    print(f"  '{text1}' (lower) == '{text3}' (lower)? {text1.lower() == text3.lower()}\n") # Expected: False (due to spaces)

    # 3. Whitespace Handling (using .strip())
    print("3. Whitespace Handling (using .strip()):")
    # The .strip() method removes leading and trailing whitespace.
    print(f"  '{text1}' == '{text3}' (stripped)? {text1 == text3.strip()}") # Expected: True
    # Combine .strip() and .lower() for robust comparison.
    print(f"  '{text1}' (lower) == '{text3}' (stripped, lower)? {text1.lower() == text3.strip().lower()}\n") # Expected: True

    # 4. Substring Check (using 'in' operator)
    print("4. Substring Check (using 'in' operator):")
    # The 'in' operator checks if a substring exists within another string.
    print(f"  '{text4}' in '{text1}'? {text4 in text1}") # Expected: True
    print(f"  'programlama' in '{text1}' (lower)? {'programlama' in text1.lower()}") # Expected: True
    print(f"  'Dünya' in '{text1}'? {'Dünya' in text1}\n") # Expected: False

    # 5. Fuzzy Matching (using difflib.SequenceMatcher)
    print("5. Fuzzy Matching (using difflib.SequenceMatcher from standard library):")
    # difflib.SequenceMatcher calculates the similarity ratio between two sequences.
    # A ratio of 1.0 means identical, 0.0 means completely different.
    matcher1_2 = difflib.SequenceMatcher(None, text1.lower(), text2.lower())
    print(f"  Similarity between '{text1}' and '{text2}' (lower): {matcher1_2.ratio():.2f}") # Expected: 1.00

    matcher1_5 = difflib.SequenceMatcher(None, text1.lower(), text5.lower())
    print(f"  Similarity between '{text1}' and '{text5}' (lower, with typo): {matcher1_5.ratio():.2f}") # Expected: high, e.g., 0.96

    matcher1_6 = difflib.SequenceMatcher(None, text1.lower(), text6.lower())
    print(f"  Similarity between '{text1}' and '{text6}' (lower): {matcher1_6.ratio():.2f}\n") # Expected: low, e.g., 0.00

    # --- Real-world Scenario: Simplified Password Validation ---
    print("--- Real-world Scenario: Simplified Password Validation ---")
    # In a real application, passwords should be hashed and salted, not stored as plain text.
    # This example demonstrates cleaning and case-insensitive comparison for user input.
    stored_password_hash = "mysecretpassword123".lower() # Simulate a stored, normalized password
    user_input_password = input("Enter password: ").strip().lower() # Normalize user input

    if user_input_password == stored_password_hash:
        print("Password matched! Access granted.")
    else:
        print("Password incorrect. Access denied.")

if __name__ == "__main__":
    demonstrate_text_comparison()
