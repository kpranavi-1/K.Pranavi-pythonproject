students = []

n = int(input("Enter number of students: "))

# Accept student details
for i in range(n):
    print("\nEnter details of Student", i + 1)

    roll_no = int(input("Enter Roll Number: "))
    name = input("Enter Name: ")

    marks = []
    for j in range(4):
        mark = float(input(f"Enter marks of Subject {j+1}: "))
        marks.append(mark)

    student = (roll_no, name, tuple(marks))
    students.append(student)

# Convert into nested tuple
students = tuple(students)

results = []

print("\n----- STUDENT GRADE REPORT -----")

for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4

    if percentage >= 90:
        grade = 'A'
    elif percentage >= 75:
        grade = 'B'
    elif percentage >= 60:
        grade = 'C'
    elif percentage >= 40:
        grade = 'D'
    else:
        grade = 'F'

    results.append((name, total, percentage, grade))

    print("\nRoll No:", roll)
    print("Name:", name)
    print("Marks:", marks)
    print("Total:", total)
    print("Percentage:", percentage)
    print("Grade:", grade)

# Topper and lowest scorer
topper = max(results, key=lambda x: x[2])
lowest = min(results, key=lambda x: x[2])

print("\n----- CLASS ANALYSIS -----")
print("Class Topper:", topper[0])
print("Highest Percentage:", topper[2])

print("Lowest Scorer:", lowest[0])
print("Lowest Percentage:", lowest[2])

# Subject-wise averages
print("\nSubject-wise Averages:")

for j in range(4):
    avg = sum(student[2][j] for student in students) / n
    print("Subject", j + 1, ":", round(avg, 2))

# Students passing all subjects
passed = 0

for roll, name, marks in students:
    if all(mark >= 40 for mark in marks):
        passed += 1

print("\nStudents Passing All Subjects:", passed)

# Rank students by percentage
ranked = tuple(
    student[0]
    for student in sorted(results, key=lambda x: x[2], reverse=True)
)

print("\nRanked Student Names:", ranked)