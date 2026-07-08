def binary_search(numbers, target):
    left, right = 0, len(numbers) - 1

    while left <= right:
        mid = (left + right) // 2

        if numbers[mid] == target:
            return mid
        elif numbers[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


numbers = []

n = int(input("Enter number of elements: "))

for i in range(n):
    value = int(input("Enter number: "))
    numbers.append(value)

numbers.sort()
print("Sorted List:", numbers)


while True:
    user_input = input("Enter number to search (or 'exit'): ")

    if user_input == "exit":
        break
    else:
        
        
        target = int(user_input)

        result = binary_search(numbers, target)

        if result != -1:
                print("Number found at index:", result)
        else:
                print("Number not found")
            