import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

categories = ["Study", "Personal", "Work", "Health"]
priorities = ["Low", "Medium", "High"]
statuses = ["Completed", "Pending", "In Progress"]

tasks = []

for i in range(1, 201):

    task = {
        "Task_ID": i,
        "Task_Name": f"Task {i}",
        "Category": random.choice(categories),
        "Priority": random.choice(priorities),
        "Status": random.choice(statuses),
        "Hours_Spent": round(random.uniform(0.5, 5.0), 2),
        "Date": (
            datetime.today() - timedelta(days=random.randint(0, 30))
        ).strftime("%Y-%m-%d")
    }

    tasks.append(task)

df = pd.DataFrame(tasks)

df.to_csv("data/tasks.csv", index=False)

print("Synthetic dataset generated successfully!")
print("\nFirst 10 records:")
print(df.head(10))

print("\nDataset information:")
print(df.info())

print("\nTotal records:", len(df))
