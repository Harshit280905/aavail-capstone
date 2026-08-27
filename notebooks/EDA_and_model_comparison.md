# EDA and Model Comparison

Use the official AAVAIL JSON files for the graded run. Include visualizations of daily revenue, purchases, stream views, revenue by country, and a baseline-vs-candidate MAE/RMSE comparison.

Example:
```python
from src.data_ingestion import load_data
import matplotlib.pyplot as plt
df=load_data("data")
daily=df.groupby("date",as_index=False)["revenue"].sum()
plt.plot(daily.date,daily.revenue)
plt.title("Daily Revenue"); plt.xlabel("Date"); plt.ylabel("Revenue"); plt.show()
```
