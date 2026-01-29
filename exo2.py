def max_of_three(*numbers):
    max = numbers[0]
    for number in numbers:
        if number > max:
            max = number
            
    return max

result = max_of_three(-5, -4, -3)
print(result)
