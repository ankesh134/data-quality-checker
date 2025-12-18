import pandas as pd
import os
print("="*60)
print("🧹 DATA QUALITY CHECKER & CLEANER".center(60))
print("Built with Python & Pandas".center(60))
print("="*60)
                        
# Ask user for file
file_name = input("\nEnter CSV file name (example: data.csv):").strip()

# Check if file exists
if not os.path.exists(file_name):
  print("\nERROR: FILE NOT FOUND.")
  print("Make sure the file is in the same folder as data_clean.py")
  exit()

# Read CSV
df = pd.read_csv(file_name)
print("\n 📂 ORIGINAL DATA:")
print(df)

print("="*40)
print("Basic Information")
print("="*40)
# Basic Information
print(f"Total Rows: {len(df)}")
print(f"Total Columns: {len(df.columns)}")
print(f"\nColumn names: {df.columns.tolist()}")
print(f"\nData Types:")
print(df.dtypes)

print("\n" + "="*40)
print("DATA QUALITY REPORT")
print("="*40)
#Missing values
print("\nMISSING VALUES:")
missing = df.isnull().sum()
for column, count in missing.items():
  if count>0:
    percentage = (count/ len(df)) * 100
    print(f"{column}: {count} ({percentage:.1f}%)")
  else:
    print(f"{column}: No Missing Values.")

# Duplicates
duplicate_count = df.duplicated().sum()
print(f"\nDUPLICATE ROWS: {duplicate_count}")
if duplicate_count>0:
  print("\nDUPLICATE ROWS FOUND:")
  print(df[df.duplicated(keep=False)])

print("\n"+"="*40)
print("CLEANING DATA")
print("="*40)
# Make a copy to clean
df_clean=df.copy()

# 1. Remove Duplicates
before=len(df_clean)
df_clean= df_clean.drop_duplicates()
after=len(df_clean)
removed = before-after
print(f"\n Removed {removed} duplicate row(s)")

# 2. Fill missing values with median
numeric_columns = df_clean.select_dtypes(include=['float64', 'int64']).columns
for col in numeric_columns:
  if df_clean[col].isnull().any(): # Added () here
    median_val= df_clean[col].median() # Added () here
    df_clean[col] = df_clean[col].fillna(median_val) # Modified to avoid inplace=True
    print(f"Filled missing {col} with median: {median_val}")

# 3. Fill missing text values with mode
text_columns= df_clean.select_dtypes(include=['object']).columns
for col in text_columns:
  if df_clean[col].isnull().any(): # Added () here
    mode_val= df_clean[col].mode()[0] # Added () here and [0] to get the first mode
    df_clean[col] = df_clean[col].fillna(mode_val) # Modified to avoid inplace=True
    print(f"Filled missing {col} with mode: {mode_val}")

print("\n"+"="*40)
print("CLEANED DATA")
print("="*40)
print(df_clean)

#Save as CSV
df_clean.to_csv('cleaned_data.csv', index=False)
print("\n Saved to 'cleaned_data.csv'")
