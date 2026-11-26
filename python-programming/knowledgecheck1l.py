value = int(input("Enter a number: "))
count = 1

while value != 1:
    if value % 2 == 0:
        value = value // 2
    else:
        value = 3 * value + 1
    count += 1

print(count)
