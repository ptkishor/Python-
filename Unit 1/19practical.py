# 1. Open the file in read mode
with open("student_report.txt", "r") as file:
    # 2. Read all the contents
    content = file.read()

# 3. Display the complete student report
print("--- Complete Student Report ---")
print(content)

# 4. Extract the marks and convert to an integer
marks = 0
for line in content.splitlines():
    # Handles lines like "Marks: 85" as well as a standalone number like "85"
    if "Marks:" in line:
        marks = int(line.split(":")[1].strip())
    elif line.strip().isdigit():
        marks = int(line.strip())

# 5. Display marks after adding 5
print("\nMarks after adding 5:", marks + 5)