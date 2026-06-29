n = int(input("Enter the number of elements in the array : "))

numbers = []

for i in range(n):
    num = int(input(f"Enter element {i+1} : "))
    numbers.append(num)
print(numbers)

largest = numbers[0]

for num in numbers:
    if num > largest and num > 0:
        largest = num

print(largest)