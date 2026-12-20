def check_palindrome(text, i, j):
    while i < j:
        if text[i] != text[j]:
            return False
        i += 1
        j -= 1
    return True


def palindrome_checker(text):
    text = text.lower()

    i = 0
    j = len(text) - 1

    while i < j:
        if text[i] != text[j]:
            if check_palindrome(text, i + 1, j) or check_palindrome(text, i, j - 1):
                return 1
            return -1

        i += 1
        j -= 1

    return 0


text = input("Enter a string: ")
print("Output:", palindrome_checker(text))