# Task 2: Student Grades

students = {
    "Rahul": "B",
    "Priya": "B",
    "Amit": "C"
}

print("Current Student Grades:")
for name, grade in students.items():
    print(name, ":", grade)

# Add a new student
new_name = input("Enter new student name: ")
new_grade = input("Enter grade: ")

if new_name in students:
    print("Student already exists!")
else:
    students[new_name] = new_grade
    print("Student added successfully!")

# Update an existing student's grade
update_name = input("Enter student name to update: ")

if update_name in students:
    update_grade = input("Enter new grade: ")
    students[update_name] = update_grade
    print("Grade updated successfully!")
else:
    print("Student not found!")

# Print all student grades
print("\nFinal Student Grades:")
for name, grade in students.items():
    print(name, ":", grade)