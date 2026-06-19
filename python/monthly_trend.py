import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel(
    r"..\data\Illegal_Immigration_Drug_Monitoring_Dataset.xlsx"
)

df["Date"] = pd.to_datetime(df["Date"])

monthly_cases = df.groupby(df["Date"].dt.month).size()

monthly_cases.plot(kind="line", marker="o")

plt.title("Monthly Cases Trend")
plt.xlabel("Month")
plt.ylabel("Number of Cases")

plt.show()