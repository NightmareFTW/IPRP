largest_palindrome = 0

for n in range(100, 1000):
    for m in range(100, 1000):
        multiplication = n * m

        if str(multiplication) == str(multiplication)[::-1]:
            if multiplication > largest_palindrome:
                largest_palindrome = multiplication

print(largest_palindrome)