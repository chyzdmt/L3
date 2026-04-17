def rle_encode(text):
    # compress string using rle method
    if not text: return ""
    res = ""
    count = 1
    for i in range(1, len(text)):
        if text[i] == text[i-1]:
            count += 1
        else:
            res += text[i-1] + str(count)
            count = 1
    res += text[-1] + str(count)
    return res

def rle_decode(text):
    # restore original string from rle
    res = ""
    for i in range(0, len(text), 2):
        res += text[i] * int(text[i+1])
    return res