def grade(Grade):
    AverageGrade = sum(Grade) / len(Grade)
    print(f"Average Grade: {AverageGrade:.2f}")
    PointGrade = ((100-AverageGrade) +10)/10
    print(f"Point Grade: {PointGrade:.2f}")
    if AverageGrade < 0:
        print("No such Grade")
    elif AverageGrade < 50:
        print("Dropped")
    elif AverageGrade < 75:
        print("Failed")
    elif AverageGrade < 80:
        print("Passed – Satisfactory")
    elif AverageGrade < 85:
        print("Passed – Good")
    elif AverageGrade < 90:
        print("Passed – Very Good")
    elif AverageGrade < 100:
        print("Passed – Excellent")
    else:
        print("Out of range or Invalid")

Grade = []
while True:
    Enter = float(input("Enter your Grade (Enter -1 to end) "))
    if Enter == -1:
        break
    elif 0 <= Enter <= 100:
        Grade.append(Enter)
    else:
        print("Invalid input")
grade(Grade)
