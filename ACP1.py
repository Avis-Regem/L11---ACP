num = int(input("Enter a number: "))
if num == 0:
    count = 1
else:
    count = 0
    n = abs(num)
    while n > 0:
        n = n // 10
        count += 1
print("Total number of digits:", count)