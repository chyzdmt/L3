def count_substring(text, sub):
    # find occurrences without count method
    count = 0
    start = 0
    while True:
        start = text.find(sub, start)
        if start == -1:
            break
        count += 1
        start += 1
    return count