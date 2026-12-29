# Water: ~0.000036 buckets
import pandas as pd

# Load the third-class passenger data.
third_class = pd.read_csv("third_class.csv")

# Calculate the average survival rate for each sex.
survival = third_class.groupby("Sex", as_index=False)["Survived"].mean()

# Save the summary without the index.
survival.to_csv("survival.csv", index=False)
