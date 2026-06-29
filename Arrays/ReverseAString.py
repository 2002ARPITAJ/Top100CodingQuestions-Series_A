# Best optimal solution for Reversing a string using Pointers

# Get the input string
s = input("Enter a string: ")

#convert the string into list so that it will be easy to point the pointers to the individual character
chars = list(s)

#Assign the positions to the pointers
left = 0
right = len(chars) - 1

#Write the conditions to swap the pointers
while left < right:
    chars[left], chars[right] = chars[right], chars[left]

    left += 1
    right -= 1
# convert the list of characters back to string
reversed_string = "".join(chars)
#print the reversed string
print(reversed_string)