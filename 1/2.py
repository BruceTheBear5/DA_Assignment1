import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('/home/khwaish-garg/Desktop/DA/ASSN-1/M25_DA_A1_Dataset1.csv')

df.columns = df.columns.str.strip()
df['Age'] = pd.to_numeric(df['Age'], errors='coerce')
df['Hours_per_week'] = pd.to_numeric(df['Hours_per_week'], errors='coerce')

plt.figure(figsize=(8,5))
df['Age'].plot(kind='hist', bins=20, edgecolor='black')
plt.title('Age Distribution')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.savefig('age_dist_before_grouping.png')
plt.show()

plt.figure(figsize=(8,5))
df['Hours_per_week'].plot(kind='hist', bins=20, edgecolor='black')
plt.title('Hours per Week Distribution')
plt.xlabel('Hours per Week')
plt.ylabel('Frequency')
plt.savefig('hours_hist_before_grouping.png')
plt.show()

def age_group(age):
    if age < 30:
        return 'Young Adult'
    elif age < 46:
        return 'Adult'
    elif age < 61:
        return 'Middle Aged'
    else:
        return 'Senior'

def work_intensity(hours):
    if hours < 35:
        return 'Part-time'
    elif hours <= 40:
        return 'Full-time'
    else:
        return 'Overtime'

df['Age_Group'] = df['Age'].apply(age_group)
df['Work_Intensity'] = df['Hours_per_week'].apply(work_intensity)

age_group_counts = df['Age_Group'].value_counts()
hours_group_counts = df['Work_Intensity'].value_counts()

plt.figure(figsize=(9,6))
age_group_counts.plot(kind='bar', color='skyblue', edgecolor='black')
plt.title('Age Group Counts')
plt.xlabel('Age Group')
plt.ylabel('Count')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('age_groups_bar.png')
plt.show()

plt.figure(figsize=(9,6))
hours_group_counts.plot(kind='bar', color='lightgreen', edgecolor='black')
plt.title('Work Intensity Groups')
plt.xlabel('Work Intensity')
plt.ylabel('Count')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('work_intensity_bar.png')
plt.show()

plt.figure(figsize=(8,6))
plt.scatter(df['Age'], df['Hours_per_week'], alpha=0.5)
plt.title('Age vs Hours per Week (Raw)')
plt.xlabel('Age')
plt.ylabel('Hours per Week')
plt.savefig('age_vs_hours_scatter_before_grouping.png')
plt.show()

plt.figure(figsize=(8,5))
sns.boxplot(x='Age_Group', y='Hours_per_week', data=df)
plt.title('Hours per Week across Age Groups')
plt.xlabel('Age Group')
plt.ylabel('Hours per Week')
plt.savefig('agegroup_vs_hours_boxplot.png')
plt.show()

crosstab_df = pd.crosstab(df['Age_Group'], df['Work_Intensity'])
plt.figure(figsize=(6,4))
sns.heatmap(crosstab_df, annot=True, fmt='d')
plt.title('Age Group vs Work Intensity')
plt.savefig('agework_crosstab_heatmap.png')
plt.show()

print("All plots saved to current directory.")
