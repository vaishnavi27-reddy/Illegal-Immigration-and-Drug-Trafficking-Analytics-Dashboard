import pandas as pd

df = pd.read_excel(
    r"..\data\Illegal_Immigration_Drug_Monitoring_Dataset.xlsx"
)

df.drop_duplicates(inplace=True)

df.to_excel(
    r"..\data\cleaned_incidents.xlsx",
    index=False
)

print("Cleaned dataset exported successfully!")