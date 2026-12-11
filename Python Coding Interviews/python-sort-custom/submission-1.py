from typing import List

def sortWord(word):
    return len(word)

def sortNum(number):
    return abs(number)

def sort_words(words: List[str]) -> List[str]:
    words.sort(key=sortWord, reverse=True)
    return words

def sort_numbers(numbers: List[int]) -> List[int]:
    numbers.sort(key=sortNum, reverse=False)
    return numbers

# do not modify below this line
print(sort_words(["cherry", "apple", "blueberry", "banana", "watermelon", "zucchini", "kiwi", "pear"]))

print(sort_numbers([1, -5, -3, 2, 4, 11, -19, 9, -2, 5, -6, 7, -4, 2, 6]))
