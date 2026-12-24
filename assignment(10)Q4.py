def Even(num):
    for i in range(2, num + 1, 2):
        print(i, end=" ")

n = int(input("Enter a number: "))

Even(n)