import pandas as pd

# Load CSV file
file_path = "appstore_instagram_reviews_anonymized.csv"

df = pd.read_csv(file_path)

# Show first 5 rows
print("\nFirst 5 Reviews:")
print(df.head())

# Dataset information
print("\nDataset Info:")
print(df.info())

# Average rating
print("\nAverage Rating:")
print(df["score"].mean())

# Rating distribution
print("\nRating Distribution:")
print(df["score"].value_counts().sort_index())

# Total reviews
print("\nTotal Reviews:")
print(len(df))
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("appstore_instagram_reviews_anonymized.csv")

df["score"].value_counts().sort_index().plot(
    kind="bar",
    color="skyblue"
)

plt.title("Instagram App Ratings")
plt.xlabel("Rating")
plt.ylabel("Number of Reviews")
plt.show()