import pandas as pd

# ----------------
# EXTRACT
# ----------------
df = pd.read_csv("employees.csv")

# ----------------
# TRANSFORM
# ----------------

# Clean column names
df.columns = df.columns.str.strip().str.lower()

# Remove duplicates
df = df.drop_duplicates()

# Handle missing values
df['salary'] = df['salary'].fillna(df['salary'].median())
df['department'] = df['department'].fillna('Unknown')

# Fix datatype
df['salary'] = df['salary'].astype(int)

# Remove invalid salaries
df = df[df['salary'] > 0]

# Create annual salary
df['annual_salary'] = df['salary'] * 12

# Create salary category
def categorize_salary(salary):
    if salary > 70000:
        return 'High'
    elif salary >= 50000:
        return 'Medium'
    else:
        return 'Low'

df['salary_category'] = df['salary'].apply(categorize_salary)

# ----------------
# VALIDATE
# ----------------
print(df.info())
print(df.isna().sum())
print(df.duplicated().sum())

# ----------------
# LOAD
# ----------------
df.to_csv("employees_cleaned.csv", index=False)