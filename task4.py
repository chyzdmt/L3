def is_palindrome(word):
    # check palindrome by comparing chars from both sides
    n = len(word)
    for i in range(n // 2):
        if word[i] != word[n - 1 - i]:
            return False
    return True