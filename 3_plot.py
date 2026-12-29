# Water: ~0.000036 buckets
import pandas as pd
import matplotlib.pyplot as plt

# Load the survival summary.
survival = pd.read_csv("survival.csv")

# Draw a bar chart of survival rates by sex.
survival.plot(x="Sex", y="Survived", kind="bar", legend=False)

# Label the chart.
plt.xlabel("Sex")
plt.ylabel("Survival rate")
plt.title("Survival rate by sex")

# Save the chart as an image.
plt.savefig("survival.png")
