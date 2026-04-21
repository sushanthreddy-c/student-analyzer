import pandas as pd
import matplotlib.pyplot as plt
import random

# 🔥 Generate larger dataset (30 students)
names = [
    "Aman", "Riya", "John", "Sara", "Rahul", "Priya", "Arjun", "Neha",
    "Kiran", "Anjali", "Vikram", "Pooja", "Rohit", "Sneha", "Manish",
    "Kavya", "Deepak", "Meena", "Suresh", "Nisha", "Varun", "Divya",
    "Ajay", "Shreya", "Karthik", "Isha", "Harsha", "Komal", "Tarun", "Rakesh"
]

data = {
    "Name": names,
    "Math": [random.randint(60, 100) for _ in range(30)],
    "Science": [random.randint(60, 100) for _ in range(30)],
    "English": [random.randint(60, 100) for _ in range(30)]
}

df = pd.DataFrame(data)

# Calculate average
df["Average"] = df[["Math", "Science", "English"]].mean(axis=1)

print("\n📊 Student Data:\n")
print(df)

# Top performer
top_student = df.loc[df["Average"].idxmax()]
print("\n🏆 Top Performer:")
print(top_student)

# Top 5 students
top5 = df.sort_values(by="Average", ascending=False).head(5)
print("\n🥇 Top 5 Students:")
print(top5)

# Subject-wise average
subject_avg = df[["Math", "Science", "English"]].mean()
print("\n📈 Subject-wise Average:")
print(subject_avg)

# 📊 Chart 1: Top 10 students
top10 = df.sort_values(by="Average", ascending=False).head(10)

plt.figure()
plt.bar(top10["Name"], top10["Average"])
plt.title("Top 10 Students (Average Marks)")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.xticks(rotation=45)
plt.show()

# 📊 Chart 2: Subject-wise average
plt.figure()
subject_avg.plot(kind='bar')
plt.title("Subject-wise Average Marks")
plt.ylabel("Marks")
plt.show()