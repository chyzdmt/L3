def count_digits(text):
    # count how many digits are in the string
    return sum(1 for char in text if char.isdigit())