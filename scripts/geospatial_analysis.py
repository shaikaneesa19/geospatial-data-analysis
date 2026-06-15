import pandas as pd
import matplotlib.pyplot as plt

# =========================
# LOAD CLEANED DATA
# =========================

try:
    df = pd.read_excel(
        r"C:/Users/shaik/OneDrive/Documents/geospatial-data-analysis/DATA/cleaned/cleaned_sales_data.xlsx"
    )

    print("===== GEOSPATIAL DATA ANALYSIS =====")
    print(df.head())

except Exception as e:
    print("Error Loading File:", e)
    exit()

# =========================
# CHECK REQUIRED COLUMNS
# =========================

required_columns = ['Region', 'Sales']

missing_cols = [col for col in required_columns if col not in df.columns]

if missing_cols:
    print("Missing Columns:", missing_cols)
    exit()

# =========================
# SALES BY REGION
# =========================

region_sales = df.groupby('Region')['Sales'].sum()

print("\n===== SALES BY REGION =====")
print(region_sales)

# =========================
# VISUALIZATION
# =========================

region_sales.plot(kind='bar')

plt.title("Sales By Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.show()

print("\n===== ANALYSIS COMPLETED =====")
