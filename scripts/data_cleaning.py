import pandas as pd
import numpy as np
import os

# =========================
# LOAD DATASET
# =========================

try:
    df = pd.read_excel(
        r"C:/Users/shaik/OneDrive/Documents/geospatial-data-analysis/data/raw/sales_data.xlsx",
        sheet_name="train"
    )

    print("===== ORIGINAL DATA =====")
    print(df.head())

except Exception as e:
    print("Error Loading File:", e)
    exit()

# =========================
# REMOVE DUPLICATES
# =========================

duplicates = df.duplicated().sum()

print("\nDuplicate Rows:", duplicates)

df = df.drop_duplicates()

print("Duplicates Removed Successfully")

# =========================
# HANDLE MISSING VALUES
# =========================

for col in df.select_dtypes(include=np.number).columns:
    df[col] = df[col].fillna(df[col].mean())

for col in df.select_dtypes(include='object').columns:
    if not df[col].mode().empty:
        df[col] = df[col].fillna(df[col].mode()[0])

print("\nMissing Values Handled Successfully")

# =========================
# CLEAN TEXT
# =========================

df.columns = df.columns.str.strip()

for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].astype(str).str.strip().str.title()

print("\nText Formatting Standardized")

# =========================
# SAVE CLEANED DATA
# =========================

output_folder = r"C:\Users\shaik\OneDrive\Documents\geospatial-data-analysis\DATA\cleaned"

os.makedirs(output_folder, exist_ok=True)

output_file = os.path.join(output_folder, "cleaned_sales_data.xlsx")

with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
    df.to_excel(writer, sheet_name='Cleaned_Data', index=False)

print("\n===== DATA CLEANING COMPLETED =====")
print("Cleaned file saved successfully")
