
numbers = [10, 20, 5, 30, 15]

def max_number(numbers):
    current_number = numbers[0]

    for num in numbers[1:]:
        if num > current_number:
            current_number = num

    return current_number

print("The largest number you entered: " + str(max_number(numbers)))

