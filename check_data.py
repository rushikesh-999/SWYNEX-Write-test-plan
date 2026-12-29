import pandas as pd

# load the practice file
df = pd.read_csv('inputs/practice-data.csv')

print("Total rows:", len(df))
print("\nMissing values:")
print(df.isnull().sum())

print("\nCases by priority:")
print(df['priority'].value_counts())

print("\nInput vs Expected Result:")
print(pd.crosstab(df['input'], df['expected_result']))