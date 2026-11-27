INPUT:

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("student.csv")

# Display dataset
print(df.head())

# Line plot
plt.plot(df["Name"], df["Marks"], marker="o")
plt.title("Line Plot")
plt.xlabel("Name")
plt.ylabel("Marks")
plt.show()

# Bar plot
plt.bar(df["Name"], df["Marks"])
plt.title("Bar Plot")
plt.xlabel("Name")
plt.ylabel("Marks")
plt.show()

# Scatter plot
plt.scatter(df["Attendance"], df["Marks"])
plt.title("Scatter Plot")
plt.xlabel("Attendance")
plt.ylabel("Marks")
plt.show()

# Heatmap
sns.heatmap(df[["Marks", "Attendance"]].corr(),
            annot=True, cmap="coolwarm")
plt.title("Heatmap")
plt.show()

OUTPUT:
    Name  Marks  Attendance
0   Amit     85          90
1   Riya     90          95
2  Karan     75          80
3  Sneha     80          85
4  Rahul     70          75










