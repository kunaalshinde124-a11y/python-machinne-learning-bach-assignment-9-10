def Sum(num):
    total = 0
    for i in range(1, num + 1):
        total = total + i

    print("Sum =", total)

n = int(input("Enter a number: "))

Sum(n)