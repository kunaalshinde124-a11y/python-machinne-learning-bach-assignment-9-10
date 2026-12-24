def Odd(num):
    for i in range(1, num + 1, 2):
        print(i, end=" ")

n = int(input("Enter a number: "))

Odd(n)