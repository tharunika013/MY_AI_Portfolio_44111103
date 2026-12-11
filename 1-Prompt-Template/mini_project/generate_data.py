
import pandas as pd
import random
import os

random.seed(42)

students = []

names = ["Arun", "Priya", "Rahul", "Divya", "Kavin",
         "Sneha", "Vijay", "Meena", "Ajay", "Anu"]

subjects = ["Python", "Java", "DBMS", "Computer Networks",
            "Mathematics", "AI"]

for i, name in enumerate(names, 1):
    for subject in subjects:
        students.append({
            "student_id": f"S{i:03}",
            "name": name,
            "subject": subject,
            "internal_marks": random.randint(15, 40),
            "external_marks": random.randint(20, 60),
            "attendance_pct": random.randint(60, 100)
        })

os.makedirs("data", exist_ok=True)

df = pd.DataFrame(students)
df.to_csv("data/student_marks.csv", index=False)

print("Dataset created successfully!")
print("Total records:", len(df))
