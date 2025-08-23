import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('/home/khwaish-garg/Desktop/DA/ASSN-1/M25_DA_A1_Dataset1.csv')

edu_counts = df['Education'].value_counts()
print(edu_counts)

plt.figure(figsize=(12,6))
edu_counts.plot(kind='bar')
plt.title('Education Level Frequencies')
plt.xlabel('Education Level')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('education_frequency.png')   
plt.show()
print("Saved: education_frequency.png")

df['Education'] = df['Education'].str.strip()  
df['Education'] = df['Education'].str.lower()  

df['Education'].value_counts()


mapping = {
    'preschool': 'Elementary',
    '1st-4th': 'Elementary',
    '5th-6th': 'Elementary',
    '7th-8th': 'Elementary',
    '9th': 'High School',
    '10th': 'High School',
    '11th': 'High School',
    '12th': 'High School',
    'hs-grad': 'High School',
    'some-college': 'Associate/Diploma',
    'assoc-voc': 'Associate/Diploma',
    'assoc-acdm': 'Associate/Diploma',
    'bachelors': 'Undergraduate',
    'masters': 'Graduate',
    'prof-school': 'Graduate',
    'doctorate': 'Graduate'
}

df['Edu_Group'] = df['Education'].map(mapping)

group_counts = df['Edu_Group'].value_counts()
print(group_counts)


plt.figure(figsize=(8,5))
group_counts.plot(kind='bar')
plt.title('Grouped Education Categories')
plt.xlabel('Education Category')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('education_grouped_bar.png') 
plt.show()
print("Saved: education_grouped_bar.png")

plt.figure(figsize=(6,6))
group_counts.plot(kind='pie', autopct='%1.1f%%', startangle=90)
plt.title('Grouped Education Distribution')
plt.ylabel('')
plt.tight_layout()
plt.savefig('education_grouped_pie.png')   
plt.show()
print("Saved: education_grouped_pie.png")
