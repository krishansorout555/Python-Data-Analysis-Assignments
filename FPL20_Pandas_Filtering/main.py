
import pandas as pd

# Read number of students
n = int(input())

# Read student records
records = []

for i in range(n):
    name, marks, attendance = input().split()

    records.append({
        "Name": name,
        "Marks": int(marks),
        "Attendance": float(attendance)
    })

# Create Pandas DataFrame
df = pd.DataFrame(records)

# Filter eligible students
eligible = df[
    (df["Marks"] >= 60) &
    (df["Attendance"] >= 75)
]

# Sort by marks descending and name alphabetically
eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

# Display eligible students
if len(eligible) == 0:
    print("No Eligible Students")
else:
    print("Eligible Students:")

    for _, student in eligible.iterrows():
        print(
            student["Name"],
            student["Marks"],
            f'{student["Attendance"]:.2f}'
        )

# Display total eligible count
print("Total Eligible:", len(eligible))
