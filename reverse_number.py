num = int(input("Enter a number: "))
rev = 0

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

print("Reverse number:", rev)


Output:
Enter a number: 1234
Reverse number: 4321