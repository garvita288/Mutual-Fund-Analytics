import pandas as pd
import os

folder_path = "data/raw"

csv_files = [file for file in os.listdir(folder_path) if file.endswith(".csv")]

for file in csv_files:

    print("=" * 80)
    print(f"Reading File: {file}")

    file_path = os.path.join(folder_path, file)

    df = pd.read_csv(file_path)

    # Shape
    print("\nShape:")
    print(df.shape)

    # Data Types
    print("\nData Types:")
    print(df.dtypes)

    # First 5 Rows
    print("\nFirst 5 Rows:")
    print(df.head())

    # Missing Values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # Duplicate Rows
    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\n")
    # =============================================================================
# FUND MASTER EXPLORATION
# =============================================================================

print("\n" + "=" * 80)
print("FUND MASTER EXPLORATION")
print("=" * 80)

# Load Fund Master dataset
fund_master = pd.read_csv("data/raw/01_fund_master.csv")

# Display first 5 rows
print("\nFirst 5 Rows of Fund Master:")
print(fund_master.head())

# Print unique Fund Houses
print("\nUnique Fund Houses:")
print(fund_master["fund_house"].unique())

# Print total number of Fund Houses
print("\nTotal Fund Houses:")
print(fund_master["fund_house"].nunique())

# Print unique Categories
print("\nUnique Categories:")
print(fund_master["category"].unique())

# Print total number of Categories
print("\nTotal Categories:")
print(fund_master["category"].nunique())

# Print unique Sub Categories
print("\nUnique Sub Categories:")
print(fund_master["sub_category"].unique())

# Print total number of Sub Categories
print("\nTotal Sub Categories:")
print(fund_master["sub_category"].nunique())

# Print unique Risk Categories
print("\nUnique Risk Categories:")
print(fund_master["risk_category"].unique())

# Print total number of Risk Categories
print("\nTotal Risk Categories:")
print(fund_master["risk_category"].nunique())

# Print unique SEBI Category Codes
print("\nUnique SEBI Category Codes:")
print(fund_master["sebi_category_code"].unique())

# Print total AMFI Codes
print("\nTotal AMFI Codes:")
print(fund_master["amfi_code"].nunique())

print("\nFund Master Exploration Completed Successfully!")

# =============================================================================
# AMFI CODE VALIDATION
# =============================================================================

print("\n" + "=" * 80)
print("AMFI CODE VALIDATION")
print("=" * 80)

# Load NAV History
nav_history = pd.read_csv("data/raw/02_nav_history.csv")

# Get unique AMFI codes from both datasets
fund_master_codes = set(fund_master["amfi_code"])
nav_history_codes = set(nav_history["amfi_code"])

# Find missing codes
missing_codes = fund_master_codes - nav_history_codes

# Print Results
print("\nTotal AMFI Codes in Fund Master:", len(fund_master_codes))
print("Total AMFI Codes in NAV History:", len(nav_history_codes))

if len(missing_codes) == 0:
    print("\n✅ All AMFI codes in Fund Master exist in NAV History.")
else:
    print("\n❌ Missing AMFI Codes:")
    print(missing_codes)