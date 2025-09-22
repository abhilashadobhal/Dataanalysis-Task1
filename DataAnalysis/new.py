import pandas as pd

# 1. Load dataset
df = pd.read_csv("Auto Sales data.csv")

# 2. Identify & handle missing values
print("Missing values before handling:\n", df.isnull().sum())
# Example: fill numeric with median, categorical with mode
for col in df.columns:
    if df[col].dtype == 'object':
        df[col].fillna(df[col].mode()[0], inplace=True)
    else:
        df[col].fillna(df[col].median(), inplace=True)

# 3. Remove duplicate rows
df.drop_duplicates(inplace=True)

# 4. Standardize text values (example: Gender, Country)
if "Gender" in df.columns:
    df["Gender"] = df["Gender"].str.strip().str.lower().replace({
        "male": "male", "m": "male", "female": "female", "f": "female"
    })
if "Country" in df.columns:
    df["Country"] = df["Country"].str.strip().str.title()

# 5. Convert date formats to consistent type
if "Date" in df.columns:
    df["Date"] = pd.to_datetime(df["Date"], errors='coerce', dayfirst=True)

# 6. Rename column headers (lowercase, no spaces)
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# 7. Fix data types (example: age as int)
if "age" in df.columns:
    df["age"] = df["age"].astype(int, errors='ignore')

# # Save cleaned dataset
df.to_csv("Auto_Sales_Cleaned.csv", index=False)

print("Data Cleaning Completed. Cleaned file saved as Auto_Sales_Cleaned.csv")

