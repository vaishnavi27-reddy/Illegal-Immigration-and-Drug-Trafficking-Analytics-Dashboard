import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel(
    r"..\data\Illegal_Immigration_Drug_Monitoring_Dataset.xlsx"
)

incident_counts = df["Incident_Type"].value_counts()

incident_counts.plot(kind="bar")

plt.title("Cases Distribution")
plt.xlabel("Incident Type")
plt.ylabel("Number of Cases")

plt.show()