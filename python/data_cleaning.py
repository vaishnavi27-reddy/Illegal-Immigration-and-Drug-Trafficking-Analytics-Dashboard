import pandas as pd

# Load dataset
df = pd.read_excel(
    r"..\data\Illegal_Immigration_Drug_Monitoring_Dataset.xlsx"
)

print("First 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nData Types:")
print(df.dtypes)

print("\nIncident Type Counts:")
print(df["Incident_Type"].value_counts())

print("\nStatus Counts:")
print(df["Status"].value_counts())

print("\nDistrict Counts:")
print(df["District"].value_counts())