import pandas as pd

# Read number of students
n = int(input())

# Store student records
students = []

for i in range(n):
    name, marks, attendance = input().split()

    students.append({
        "Name": name,
        "Marks": int(marks),
        "Attendance": int(attendance)
    })

# Create Pandas DataFrame
df = pd.DataFrame(students)

# Filter eligible students
eligible = df[
    (df["Marks"] >= 60) &
    (df["Attendance"] >= 75)
]

# Sort by marks descending and name ascending
eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

# Display result
if eligible.empty:
    print("No Eligible Students")
else:
    print(eligible.to_string(index=False))

print("Total Eligible Count:", len(eligible))