def check_palindrome(s):

    assert s != "", "String cannot be empty."

    if s == s[::-1]:
        print("String is palindrome.")
    else:
        print("String is not palindrome.")


try:
    word = input("Enter a word: ")
    check_palindrome(word)

except AssertionError as e:
    print("AssertionError:", e)