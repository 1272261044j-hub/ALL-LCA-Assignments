INPUT:

import pandas as pd

# Create sample data
data = {
    "Name": ["Amit", "Riya", "Karan", "Sneha", "Riya"],
    "Marks": [85, 90, None, 75, 90],
    "City": ["Pune", "Mumbai", "Pune", None, "Mumbai"]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Display first five rows
print("\nFirst five rows:")
print(df.head())

# Display dataset information
print("\nDataset Information:")
print(df.info())

# Display statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Handle missing values
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["City"] = df["City"].fillna("Unknown")

# Remove duplicate rows
df = df.drop_duplicates()

print("\nPreprocessed Data:")
print(df)

OUTPUT:
Original Data:
    Name  Marks    City
0   Amit   85.0    Pune
1   Riya   90.0  Mumbai
2  Karan    NaN    Pune
3  Sneha   75.0    None
4   Riya   90.0  Mumbai

Missing Values:
Name     0
Marks    1
City     1

Preprocessed Data:
    Name  Marks     City
0   Amit   85.0     Pune
1   Riya   90.0   Mumbai
2  Karan   85.0     Pune
3  Sneha   75.0  Unknown
