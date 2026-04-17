def most_frequent_symbols(text, symbols):
    # find which symbols from set appear most often
    counts = {s: text.count(s) for s in symbols}
    max_val = max(counts.values()) if counts else 0
    return [s for s, v in counts.items() if v == max_val and v > 0]