# -----------------------------------------------
# STUDENT PERFORMANCE ANALYZER
# -----------------------------------------------

students = [
    {"name": "Pramod", "math": 85, "vlsi": 78, "python": 92},
    {"name": "Rohan", "math": 90, "vlsi": 88, "python": 75},
    {"name": "Anita", "math": 76, "vlsi": 95, "python": 89},
    {"name": "Vaishnavi", "math": 92, "vlsi": 81, "python": 84},
]

# 1. Function to calculate total marks
def calculate_total(student):
    return student["math"] + student["vlsi"] + student["python"]

# 2. Add new key 'total' to each dictionary
for s in students:
    s["total"] = calculate_total(s)

# 3. Sort students by total marks (descending)
students_sorted = sorted(students, key=lambda x: x["total"], reverse=True)

# 4. Identify topper and lowest performer
topper = students_sorted[0]
lowest = students_sorted[-1]

# Subject-wise highest scores
highest_math = max(students, key=lambda x: x["math"])
highest_vlsi = max(students, key=lambda x: x["vlsi"])
highest_python = max(students, key=lambda x: x["python"])

# 5. Save the report to a text file
report = ""

report += "------ STUDENT PERFORMANCE REPORT ------\n\n"
report += ">>> Sorted by Total Marks (High to Low)\n"
for s in students_sorted:
    report += f"{s['name']} - Math: {s['math']} | VLSI: {s['vlsi']} | Python: {s['python']} | TOTAL: {s['total']}\n"

report += "\n>>> Top Performer:\n"
report += f"{topper['name']} with {topper['total']} marks\n"

report += "\n>>> Lowest Performer:\n"
report += f"{lowest['name']} with {lowest['total']} marks\n"

report += "\n>>> Subject-wise Toppers:\n"
report += f"Math     : {highest_math['name']} ({highest_math['math']})\n"
report += f"VLSI     : {highest_vlsi['name']} ({highest_vlsi['vlsi']})\n"
report += f"Python   : {highest_python['name']} ({highest_python['python']})\n"

# Writing into a file
with open("student_report.txt", "w") as file:
    file.write(report)

print("Report generated successfully as student_report.txt")