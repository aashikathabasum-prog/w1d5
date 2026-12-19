import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
data = {
    'Student': ['Asha', 'Ravi', 'Priya', 'Sara', 'Rahul',
                'Anu', 'Kiran', 'Meena', 'Arun', 'Divya'],
    'Marks': [85, 70, 90, 95, 65, 80, 75, 88, 60, 92],
    'Attendance': [90, 75, 95, 98, 70, 85, 80, 92, 65, 96],
    'Study_Hours': [5, 3, 6, 7, 2, 4, 3, 5, 2, 6]
}
df = pd.DataFrame(data)
print("Student Dataset:")
print(df)
plt.figure(figsize=(8, 5))
plt.bar(df['Student'], df['Marks'], color='skyblue')
plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Marks Comparison")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
plt.figure(figsize=(8, 5))
plt.plot(df['Student'], df['Marks'], marker='o',
         color='green')
plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Marks Line Graph")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
plt.figure(figsize=(8, 5))
sns.histplot(df['Marks'], bins=5, kde=True)
plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x='Study_Hours',
                y='Marks', hue='Attendance',
                palette='viridis', s=100)
plt.title("Study Hours vs Marks")
plt.show()
plt.figure(figsize=(8, 5))
sns.boxplot(y=df['Marks'])
plt.title("Box Plot of Student Marks")
plt.ylabel("Marks")
plt.show()
plt.figure(figsize=(8, 5))
sns.heatmap(df[['Marks', 'Attendance',
                'Study_Hours']].corr(),
            annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.show()
print("\nStatistical Summary:")
print(df.describe())

print("\nCorrelation:")
print(df[['Marks', 'Attendance',
          'Study_Hours']].corr())
df.to_csv("student_data.csv", index=False)

print("\nVisualisation completed successfully!")
