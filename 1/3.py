import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('/home/khwaish-garg/Desktop/DA/ASSN-1/M25_DA_A1_Dataset1.csv')
df.columns = df.columns.str.strip()

df['Age'] = pd.to_numeric(df['Age'], errors='coerce')
df['Hours_per_week'] = pd.to_numeric(df['Hours_per_week'], errors='coerce')
df['Capital_Gain'] = pd.to_numeric(df['Capital_Gain'], errors='coerce')
df['Capital_Loss'] = pd.to_numeric(df['Capital_Loss'], errors='coerce')

plt.figure(figsize=(8,5))
df['Capital_Gain'].plot(kind='hist', bins=20, edgecolor='black')
plt.title('Capital Gain Distribution (Overall)')
plt.xlabel('Capital Gain')
plt.ylabel('Frequency')
plt.savefig('capital_gain_hist_overall.png')
plt.show()

plt.figure(figsize=(8,5))
df['Capital_Loss'].plot(kind='hist', bins=20, edgecolor='black')
plt.title('Capital Loss Distribution (Overall)')
plt.xlabel('Capital Loss')
plt.ylabel('Frequency')
plt.savefig('capital_loss_hist_overall.png')
plt.show()

nonzero_gain = df[df['Capital_Gain'] > 0]['Capital_Gain']
nonzero_loss = df[df['Capital_Loss'] > 0]['Capital_Loss']

plt.figure(figsize=(8,5))
nonzero_gain.plot(kind='hist', bins=20, edgecolor='black')
plt.title('Capital Gain (Non-zero Only)')
plt.xlabel('Capital Gain')
plt.ylabel('Frequency')
plt.savefig('capital_gain_nonzero_hist.png')
plt.show()

plt.figure(figsize=(8,5))
nonzero_loss.plot(kind='hist', bins=20, edgecolor='black')
plt.title('Capital Loss (Non-zero Only)')
plt.xlabel('Capital Loss')
plt.ylabel('Frequency')
plt.savefig('capital_loss_nonzero_hist.png')
plt.show()


has_activity = df[(df['Capital_Gain'] > 0) | (df['Capital_Loss'] > 0)]
proportion = len(has_activity) / len(df)
print(f"Overall proportion with any capital activity: {proportion*100:.2f}%")

df['Net_Capital'] = df['Capital_Gain'] - df['Capital_Loss']
df['Capital_Active'] = ((df['Capital_Gain'] > 0) | (df['Capital_Loss'] > 0)).astype(int)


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

age_stats = df.groupby('Age_Group').agg(
    Avg_Net_Capital=('Net_Capital', 'mean'),
    Activity_Proportion=('Capital_Active', 'mean')
)

work_stats = df.groupby('Work_Intensity').agg(
    Avg_Net_Capital=('Net_Capital', 'mean'),
    Activity_Proportion=('Capital_Active', 'mean')
)

print("Age Group Stats:\n", age_stats)
print("\nWork Intensity Stats:\n", work_stats)


plt.figure(figsize=(9,6))
age_stats['Avg_Net_Capital'].plot(kind='bar')
plt.title('Average Net Capital by Age Group')
plt.ylabel('Average Net Capital')
plt.xlabel('Age Group')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('avg_net_by_age_group.png')
plt.show()

plt.figure(figsize=(9,6))
work_stats['Avg_Net_Capital'].plot(kind='bar')
plt.title('Average Net Capital by Work Intensity')
plt.ylabel('Average Net Capital')
plt.xlabel('Work Intensity')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('avg_net_by_work_intensity.png')
plt.show()

plt.figure(figsize=(9,6))
(age_stats['Activity_Proportion']*100).plot(kind='bar', color='coral')
plt.title('Percentage of Capital Activity by Age Group')
plt.ylabel('Percent (%)')
plt.xlabel('Age Group')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('capital_activity_by_age.png')
plt.show()

plt.figure(figsize=(9,6))
(work_stats['Activity_Proportion']*100).plot(kind='bar', color='teal')
plt.title('Percentage of Capital Activity by Work Intensity')
plt.ylabel('Percent (%)')
plt.xlabel('Work Intensity')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('capital_activity_by_work.png')
plt.show()


pivot_table = df.pivot_table(values='Net_Capital', index='Age_Group', columns='Work_Intensity', aggfunc='mean')
plt.figure(figsize=(7,5))
sns.heatmap(pivot_table, annot=True, fmt='.1f')
plt.title('Mean Net Capital: Age vs Work Intensity')
plt.savefig('net_heatmap_age_vs_work.png')
plt.show()

pivot_activity = df.pivot_table(values='Capital_Active', index='Age_Group', columns='Work_Intensity', aggfunc='mean') * 100   
plt.figure(figsize=(7,5))
sns.heatmap(pivot_activity, annot=True, fmt='.1f')
plt.title('Proportion of Capital Activity (%): Age vs Work Intensity')
plt.tight_layout()
plt.savefig('capital_activity_heatmap.png')
plt.show()


print("All plots saved successfully.")
