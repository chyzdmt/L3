def censor_text(text, forbidden):
    # replace forbidden words with censor tag
    new_text = text
    for word in forbidden:
        new_text = new_text.replace(word, "[ЦЕНЗУРА]")
    return new_text