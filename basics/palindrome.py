from reverseString import reverse_string

def is_palindrome(word):
    word = word.casefold()
    word = word.replace(' ', '')

    if word == reverse_string(word):
        return True
    else:
        return False


print(is_palindrome('ey E'))

