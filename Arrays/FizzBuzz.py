# If number is divisible by 3 → print "Fizz"
# If number is divisible by 5 → print "Buzz"
# If number is divisible by both 3 and 5 → print "FizzBuzz"
# Otherwise print the number itself

n = int(input("Enter the number : "))


for num in range(1,n+1):
    if num % 3 == 0 and num % 5 == 0:
        print("FizzBuzz")
    elif num % 3 == 0:
        print("Fizz")
    elif num % 5 == 0:
        print("Buzz")
    else:
        print(num)