
import pandas as pd

# Read number of students
n = int(input())

# Read student records
records = []

for i in range(n):
    name, m1, m2, m3, attendance = input().split()

    records.append({
        "Name": name,
        "Subject1": int(m1),
        "Subject2": int(m2),
        "Subject3": int(m3),
        "Attendance": float(attendance)
    })

# Create DataFrame
df = pd.DataFrame(records)

# Calculate student averages
df["Average"] = df[["Subject1", "Subject2", "Subject3"]].mean(axis=1)

# Calculate Pass or Fail
df["Result"] = (
    (df[["Subject1", "Subject2", "Subject3"]] >= 40).all(axis=1)
    & (df["Attendance"] >= 75)
).map({True: "Pass", False: "Fail"})

# Calculate class average
class_average = df["Average"].mean()

# Find topper (first student wins ties)
topper_index = df["Average"].idxmax()
topper = df.loc[topper_index, "Name"]
topper_average = df.loc[topper_index, "Average"]

# Count passing students
pass_count = (df["Result"] == "Pass").sum()

# Find failed students in input order
failed_students = df.loc[df["Result"] == "Fail", "Name"].tolist()

# Display report
print("Class Average:", f"{class_average:.2f}")
print("Topper:", topper, f"{topper_average:.2f}")
print("Students Passed:", pass_count)

if len(failed_students) == 0:
    print("Failed Students: None")
else:
    print("Failed Students:", " ".join(failed_students))

# Save report
df.to_csv("student_report.csv", index=False)

print("Report saved to student_report.csv")
