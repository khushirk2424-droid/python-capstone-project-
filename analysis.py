import pandas as pd

df = pd.read_csv('students.csv')

print("--- ORIGINAL STUDENT DATA ---")
print(df)
print("\n" + "="*40 + "\n")

df['Total'] = df['Math'] + df['Science'] + df['English']
df['Percentage'] = round((df['Total'] / 300) * 100, 2)
df['Result'] = df['Percentage'].apply(lambda x: 'Pass' if x >= 40 else 'Fail')

print("--- UPDATED DATAFRAME WITH RESULTS ---")
print(df[['Roll_No', 'Name', 'Total', 'Percentage', 'Result']])
print("\n" + "="*40 + "\n")

toppers = df[df['Percentage'] > 85]
print("--- TOPPERS (> 85%) ---")
print(toppers[['Name', 'Class', 'Percentage']])
print("\n")

needs_attention = df[(df['Result'] == 'Fail') | (df['Attendance'] < 75)]
print("--- STUDENTS NEEDING ATTENTION (Fail or Low Attendance) ---")
print(needs_attention[['Name', 'Percentage', 'Attendance', 'Result']])
print("\n")

class_10a_math = df[(df['Class'] == '10A') & (df['Math'] >= 80)]
print("--- CLASS 10A MATH STARS (>= 80) ---")
print(class_10a_math[['Name', 'Math']])
print("\n" + "="*40 + "\n")

print("--- SUBJECT-WISE AVERAGE MARKS ---")
print(df[['Math', 'Science', 'English']].mean().round(2))

toppers.to_csv('toppers_list.csv', index=False)
print("\nSuccess: 'toppers_list.csv' file has been generated!")
