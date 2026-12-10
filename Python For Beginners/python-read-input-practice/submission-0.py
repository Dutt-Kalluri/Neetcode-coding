def add_two_numbers() -> int:
    addition=0
    car = input()
    cat = [int(x) for x in car.split(",")]
    addition = cat[0] + cat[1]
    return addition
    



# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())