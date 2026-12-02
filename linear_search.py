numbers = [10, 20, 30, 40]
target = 30

for index, number in enumerate(numbers):
    if number == target:
        print(f"{target} found at index {index}.")
        break
else:
    print(f"{target} was not found.")
