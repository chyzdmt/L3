def vowel_consonant_ratio(text):
    # calculate percent of vowels and consonants
    vowels = "aeiouyAEIOUY"
    letters = [c for c in text if c.isalpha()]
    if not letters: return 0, 0
    v_count = sum(1 for c in letters if c in vowels)
    c_count = len(letters) - v_count
    return (v_count / len(letters)) * 100, (c_count / len(letters)) * 100