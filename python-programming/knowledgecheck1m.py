score = 0

ans1 = int(input("5 + 3 = "))
if ans1 == 8:
    score = score + 1

ans2 = int(input("12 - 4 = "))
if ans2 == 8:
    score = score + 1

ans3 = int(input("6 * 7 = "))
if ans3 == 42:
    score = score + 1

ans4 = int(input("15 - 5 = "))
if ans4 == 10:
    score = score + 1

ans5 = int(input("9 + 10 = "))
if ans5 == 19:
    score = score + 1

percentage = int((score / 5) * 100)
print(f"{percentage}%")
