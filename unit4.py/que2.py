import csv
import json
import xml.etree.ElementTree as ET

# Create CSV file
data = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Amit", "CSE", 85, "Pass"],
    [2, "Riya", "IT", 90, "Pass"],
    [3, "Rahul", "CSE", 45, "Pass"],
    [4, "Priya", "ECE", 35, "Fail"],
    [5, "Neha", "IT", 78, "Pass"],
    [6, "Rohan", "ECE", 88, "Pass"],
    [7, "Anjali", "CSE", 92, "Pass"],
    [8, "Karan", "IT", 30, "Fail"],
    [9, "Sneha", "ECE", 75, "Pass"],
    [10, "Vikas", "CSE", 65, "Pass"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

# Read CSV file
students = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = int(row["Score"])
        students.append(row)

# Calculate statistics
scores = [s["Score"] for s in students]

print("Total Students:", len(students))
print("Average Score:", sum(scores) / len(scores))
print("Minimum Score:", min(scores))
print("Maximum Score:", max(scores))

# Group count
print("\nBranch-wise Count:")

branches = {}

for student in students:
    branch = student["Branch"]
    branches[branch] = branches.get(branch, 0) + 1

for branch, count in branches.items():
    print(branch, ":", count)

# Filter students with score >= 50
filtered = [s for s in students if s["Score"] >= 50]

print("\nQualified Students:")

for student in filtered:
    print(student["Name"], student["Score"])

# Export JSON
with open("students.json", "w") as file:
    json.dump(filtered, file, indent=4)

# Export XML
root = ET.Element("Students")

for student in filtered:
    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():
        child = ET.SubElement(student_element, key)
        child.text = str(value)

tree = ET.ElementTree(root)
tree.write("students.xml", encoding="utf-8", xml_declaration=True)

# Export HTML
with open("students.html", "w") as file:
    file.write("""
    <html>
    <head>
    <title>Student Report</title>
    <style>
    table {border-collapse: collapse; width: 70%;}
    th, td {border: 1px solid black; padding: 10px;}
    th {background-color: lightblue;}
    </style>
    </head>
    <body>
    <h2>Student Performance Report</h2>
    <table>
    <tr><th>ID</th><th>Name</th><th>Branch</th>
    <th>Score</th><th>Status</th></tr>
    """)

    for s in filtered:
        file.write(
            f"<tr><td>{s['ID']}</td><td>{s['Name']}</td>"
            f"<td>{s['Branch']}</td><td>{s['Score']}</td>"
            f"<td>{s['Status']}</td></tr>"
        )

    file.write("</table></body></html>")

print("\nCSV, JSON, XML and HTML files created successfully!")