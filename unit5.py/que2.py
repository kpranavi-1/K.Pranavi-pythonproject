import pandas as pd
import matplotlib.pyplot as plt

# Create student dataset
data = {
    'Name': [
        'Amit', 'Riya', 'Rahul', 'Priya', 'Neha',
        'Rohan', 'Anjali', 'Karan', 'Sneha', 'Vikas',
        'Pooja', 'Arjun', 'Simran', 'Raj', 'Meena',
        'Akash', 'Kavya', 'Manish', 'Isha', 'Varun'
    ],
    'Maths': [85, 90, 65, 78, 92, 55, 88, 45, 76, 80,
              95, 60, 72, 83, 68, 91, 74, 50, 87, 79],
    'Science': [80, 95, 70, 75, 89, 60, 92, 40, 82, 85,
                90, 65, 78, 88, 72, 94, 76, 55, 84, 81],
    'English': [75, 85, 68, 80, 95, 58, 90, 42, 78, 82,
                93, 62, 74, 86, 70, 89, 79, 52, 91, 83],
    'Computer': [90, 92, 75, 85, 96, 65, 94, 48, 88, 87,
                 98, 70, 80, 91, 76, 95, 82, 60, 93, 86],
    'History': [70, 88, 72, 76, 90, 62, 85, 50, 80, 78,
                92, 68, 75, 84, 73, 90, 77, 58, 89, 80]
}

df = pd.DataFrame(data)

# Calculate total and percentage
subjects = ['Maths', 'Science', 'English', 'Computer', 'History']

df['Total'] = df[subjects].sum(axis=1)
df['Percentage'] = df['Total'] / 5

# Grade calculation
def grade(p):
    if p >= 90:
        return 'A'
    elif p >= 75:
        return 'B'
    elif p >= 60:
        return 'C'
    elif p >= 40:
        return 'D'
    else:
        return 'F'

df['Grade'] = df['Percentage'].apply(grade)

print("Student Performance Report")
print(df)

# Subject averages
averages = df[subjects].mean()

# Bar Chart
plt.figure(figsize=(8, 5))
bars = plt.bar(subjects, averages, label='Average Marks')

plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.legend()
plt.grid(axis='y')

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height(),
        round(bar.get_height(), 2),
        ha='center'
    )

plt.savefig("bar_chart.png", dpi=300)
plt.show()

# Pie Chart
grade_count = df['Grade'].value_counts()

plt.figure(figsize=(7, 7))
plt.pie(
    grade_count,
    labels=grade_count.index,
    autopct='%1.1f%%',
    explode=[0.1] + [0] * (len(grade_count)-1)
)

plt.title("Grade Distribution")
plt.legend()
plt.savefig("pie_chart.png", dpi=300)
plt.show()

# Histogram
plt.figure(figsize=(8, 5))

plt.hist(df['Percentage'], bins=6, edgecolor='black',
         label='Student Percentage')

plt.title("Distribution of Student Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis='y')

plt.savefig("histogram.png", dpi=300)
plt.show()

print("\nAll three charts saved successfully!")