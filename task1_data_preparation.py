
import pandas as pd

# Load dataset
df = pd.read_csv("churn.csv")

# Display original dataset
print("Original Dataset:")
print(df.head())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Handle missing values
for column in df.columns:
    if df[column].dtype == "object":
        df[column] = df[column].fillna(
            df[column].mode()[0]
        )
    else:
        df[column] = df[column].fillna(
            df[column].median()
        )

# Convert categorical columns into numerical columns
df = pd.get_dummies(df, drop_first=True)

# Display cleaned dataset
print("\nCleaned Dataset:")
print(df.head())

# Save cleaned dataset
df.to_csv("cleaned_churn.csv", index=False)

print("\nTask 1 Completed Successfully!")
