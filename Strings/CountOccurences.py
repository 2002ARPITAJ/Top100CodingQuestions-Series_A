# # Method 1 using for loops
s = input("Enter a string: ")
ch = input("Enter character to count: ")

count = 0

for c in s:
    if c == ch:
        count += 1

print(f"{ch} occurs {count} times")

#Method 2 using built in method

s = input("Enter a string : ")
ch = input("Enter character to count : ")

print(f"{ch} occurs {s.count(ch)} times")

#Method 3 using hash maps

s = input("Enter a string : ").lower().replace(" ", "")

freq = {}

for ch in s:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

print(freq)