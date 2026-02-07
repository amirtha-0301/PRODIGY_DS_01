import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Mall_Customers.csv")

# Display first few rows
print(df.head())

# Histogram: Age Distribution
plt.figure(figsize=(8, 5))
plt.hist(df['Age'], bins=10)
plt.title("Age Distribution of Mall Customers")
plt.xlabel("Age")
plt.ylabel("Number of Customers")
plt.show()

# Bar Chart: Gender Distribution
plt.figure(figsize=(6, 4))
df['Gender'].value_counts().plot(kind='bar')
plt.title("Gender Distribution of Mall Customers")
plt.xlabel("Gender")
plt.ylabel("Number of Customers")
plt.show()
