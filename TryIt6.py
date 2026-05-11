import numpy as np



print("Try It 1")

years_exp = np.array([1, 3, 5, 7, 10, 12, 15])   # added 2 more
print("Years of Experience:", years_exp)

salaries = np.array([[50, 60, 70], [80, 90, 100], [110, 120, 130]])  # added row
print("Salary Matrix:\n", salaries)

zeros_array = np.zeros((2, 2))
ones_array = np.ones((2, 3))
print("Zeros Array:\n", zeros_array)
print("Ones Array:\n", ones_array)

identity_matrix = np.eye(3)
print("3x3 Identity Matrix:\n", identity_matrix)



print("Try It 2")

exp_plus_5 = years_exp + 5
print("Years + 5:", exp_plus_5)

exp_times_2 = years_exp * 2
print("Years * 2:", exp_times_2)

sample1 = np.array([1, 2, 3])
sample2 = np.array([4, 5, 6])
dot_result = np.dot(sample1, sample2)
print("Dot Product:", dot_result)

print("Years - 2:", years_exp - 2)
print("Years / 2:", years_exp / 2)

print("Exponential:", np.exp(years_exp))
print("Logarithm:", np.log(years_exp))



print("Try It 3")

print("First year of experience:", years_exp[0])
print("First two salaries:", salaries[0, :2])
print("Second column salaries:", salaries[:, 1])
print("Last year of experience:", years_exp[-1])

print("Reversed years:", years_exp[::-1])
print("Subgroup salaries:\n", salaries[1:, 1:])



print("Try It 4")

reshaped_exp = np.reshape(np.arange(1, 9), (2, 4))
print("Reshaped Experience Array:\n", reshaped_exp)

flattened_exp = reshaped_exp.flatten()
print("Flattened Array:", flattened_exp)

print("Transposed Array:\n", reshaped_exp.T)



print("Try It 5")

bonus = np.array([5, 10, 15])
salaries_with_bonus = salaries + bonus
print("Salaries after bonus:\n", salaries_with_bonus)

scaling_factor = 1.1
scaled_salaries = salaries * scaling_factor
print("Scaled Salaries:\n", scaled_salaries)



print("Try It 6")

print("Mean experience:", np.mean(years_exp))
print("Std deviation of experience:", np.std(years_exp))
print("Max salary:", np.max(salaries), "Min salary:", np.min(salaries))
print("Sum of all salaries:", np.sum(salaries))

print("Median experience:", np.median(years_exp))
print("90th percentile salary:", np.percentile(salaries, 90))



print("Try It 7")

angles = np.array([0, np.pi/4, np.pi/2])
print("Sine of angles:", np.sin(angles))
print("Cosine of angles:", np.cos(angles))

salary_sums = np.apply_along_axis(np.sum, 1, salaries)
print("Sum of Salaries per person:", salary_sums)

print("Square roots of years:", np.sqrt(years_exp))
print("Log of salaries:", np.log(salaries))

def custom_func(arr):
    return arr.max() - arr.min()

range_per_row = np.apply_along_axis(custom_func, 1, salaries)
print("Range of salaries per row:", range_per_row)



print("Try It 8")

import pandas as pd

data = np.random.randint(1, 50, size=(5, 3))
df_data = pd.DataFrame(data, columns=['X', 'Y', 'Z'])
print("Generated Data:\n", df_data)

df_data['Log_X'] = np.log(df_data['X'])
df_data['Sqrt_Y'] = np.sqrt(df_data['Y'])
print("DataFrame with NumPy Transformations:\n", df_data)

print("Correlation Matrix:\n", df_data.corr())

print("Column Means:\n", df_data.mean())
print("Column Medians:\n", df_data.median())
print("Squared Z:\n", np.square(df_data['Z']))



print("Try It 9")

df_data.to_csv('sample_data.csv', index=False)
print("Data saved to 'sample_data.csv'.")

df_imported = pd.read_csv('sample_data.csv')
print("Imported DataFrame:\n", df_imported)

summary_stats = df_imported.describe()
print("Summary Statistics:\n", summary_stats)

print("Column Means:\n", df_imported.mean())
print("Column Standard Deviations:\n", df_imported.std())

df_imported['Sum_XY'] = df_imported['X'] + df_imported['Y']
print("Modified DataFrame:\n", df_imported)

df_imported.to_csv('sample_data_modified.csv', index=False)
print("Modified data saved to 'sample_data_modified.csv'.")



print("Try It 10")

import pandas as pd
import numpy as np

df_kaggle = pd.read_csv('survey_results_public.csv')
print("Loaded Dataset:\n", df_kaggle.head())

df_subset = df_kaggle[['Country', 'EdLevel', 'YearsCodePro', 'ConvertedCompYearly']]
print("Subset of Data:\n", df_subset.head())

df_clean = df_subset.dropna()
print("Cleaned Data:\n", df_clean.head())

# Convert YearsCodePro to numeric (invalid entries become NaN)
df_clean['YearsCodePro'] = pd.to_numeric(df_clean['YearsCodePro'], errors='coerce')

# Drop rows where conversion failed
df_clean = df_clean.dropna(subset=['YearsCodePro'])

# Categorize experience
df_clean['ExperienceLevel'] = np.where(df_clean['YearsCodePro'] >= 10, 'Senior', 'Junior')

grouped_data = df_clean.groupby(['Country', 'ExperienceLevel'])['ConvertedCompYearly'].mean()
print("Grouped Average Salary:\n", grouped_data.head())

grouped_data = grouped_data.reset_index()
print("Formatted Grouped Data:\n", grouped_data.head())