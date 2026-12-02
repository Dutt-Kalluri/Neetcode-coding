def remove_fourth_character(word: str) -> str:
    old = word[:3]
    new = word[4:]

    return old+new


# do not modify below this line
print(remove_fourth_character("NeetCode"))
print(remove_fourth_character("Hello"))