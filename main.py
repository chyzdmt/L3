import task1, task2, task3, task4, task5, task7, task8, task9, task10, task11, task12, task13, task14

def main():
    # test task 1
    print("task 1:", task1.count_digits("hello 123 world 45"))
    
    # test task 2
    print("task 2:", task2.count_substring("banana", "ana"))
    
    # test task 3
    print("task 3:", task3.unique_words("apple banana apple orange"))
    
    # test task 4
    print("task 4:", task4.is_palindrome("madam"))
    
    # test task 5
    print("task 5:", task5.most_frequent_symbols("aaabbc", {"a", "b", "z"}))
    
    
    # test task 7
    print("task 7:", task7.is_valid_identifier("_myVar123"))
    
    # test task 8
    path = ["North 5", "East 3", "South 2", "Treasure!"]
    print("task 8:", task8.find_treasure(path))
    
    # test task 9
    print("task 9:", task9.mask_card("1234567812345678"))
    
    # test task 10
    print("task 10:", task10.reverse_words("hello world"))
    
    # test task 11
    v, c = task11.vowel_consonant_ratio("python")
    print(f"task 11: vowels {v:.1f}% consonants {c:.1f}%")
    
    # test task 12
    print("task 12:", task12.censor_text("bad word here", ["bad", "word"]))
    
    # test task 13
    encoded = task13.rle_encode("aaabbc")
    print("task 13 encode:", encoded)
    print("task 13 decode:", task13.rle_decode(encoded))
    
    # test task 14 (variant 3)
    print("task 14:", task14.evaluate_expression("10 + 5 * 2 / 4"))

if __name__ == "__main__":
    main()