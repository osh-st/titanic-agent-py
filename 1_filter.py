# Water: ~0.000036 buckets
import pandas as pd

# Load the original passenger data.
titanic = pd.read_csv("titanic.csv")

# Keep only passengers in third class.
third_class = titanic[titanic["Pclass"] == 3]

# Save the selected passengers without the index.
third_class.to_csv("third_class.csv", index=False)
