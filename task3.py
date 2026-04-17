def unique_words(text):
    # get list of words without duplicates
    words = text.split()
    return list(set(words))