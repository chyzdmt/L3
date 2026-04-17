def reverse_words(sentence):
    # reverse every word but keep order
    words = sentence.split()
    return " ".join(word[::-1] for word in words)