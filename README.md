import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("Mall_Customers.csv")
df.head()
df.columns
plt.figure(figsize=(8,5))
plt.hist(df['Age'], bins=10)
plt.title("Age Distribution of Mall Customers")
plt.xlabel("Age")
plt.ylabel("Number of Customers")
plt.show()
df['Gender'].value_counts().plot(kind='bar', figsize=(6,4))
plt.title("Gender Distribution of Mall Customers")
plt.xlabel("Genre")
plt.ylabel("Number of Customers")
plt.show()


