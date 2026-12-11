# Task 3: Write to a File

file = open("student.txt", "w")
file.write("Name: Neha\n")
file.write("Course: DevOps\n")
file.write("Assignment: Python and Bash\n")
file.close()

print("Data written successfully!")

# Task 4: Read from a File

file = open("student.txt", "r")
content = file.read()
print("\nFile Content:")
print(content)
file.close()