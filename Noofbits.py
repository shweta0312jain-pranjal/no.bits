def numberofBits(n):
    count = 0
    while (n > 0):
        count += 1
        n = n >> 1
    return count

num = int(input("Enter a number: "))
print("Number of bits:", numberofBits(num))