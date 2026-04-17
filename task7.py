def is_valid_identifier(s):
    # check if string is valid python identifier
    if not s or not (s[0].isalpha() or s[0] == '_'):
        return False
    for char in s[1:]:
        if not (char.isalnum() or char == '_'):
            return False
    return True