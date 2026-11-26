score = int(input("Average test score: "))
attendance = int(input("Attendance: "))

if score >= 85 and attendance >= 90:
    print("Student is a honors student")
elif score >= 70 and attendance >= 75:
    print("Student is a passing student")
else:
    print("Student is a failing student")
