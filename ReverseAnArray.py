#Get the number of elements to be present in array
n = int(input("Enter the number of elements in an array : "))
# Declare an empty array
numbers = []
# Use the for loop to put the elements in the array
for i in range(n):
    num = int(input(f"Enter elements {i+1} : "))
    numbers.append(num)
#print the array
print(numbers)

#Assign the positions to the pointers
left = 0
right = len(numbers)-1

#write the conditions to swap the pointer's elements
while left < right:
    numbers[left], numbers[right] = numbers[right], numbers[left]

    left += 1
    right -= 1
#print the reversed array
print(numbers)