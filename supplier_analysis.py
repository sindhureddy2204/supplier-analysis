import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("supplier_data.csv")


print("📦 Preview of Dataset:")
print(df.head())


print("\n📊 Dataset Statistics:")
print(df.describe())

top_suppliers = df.sort_values(by='Rating', ascending=False).head()
print("\n Top 5 Suppliers by Rating:")
print(top_suppliers[['Supplier Name', 'Rating']])


plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x='Delivery Time (Days)', y='Rating', hue='Category')
plt.title("Delivery Time vs Rating")
plt.savefig("delivery_vs_rating.png")
plt.show()


plt.figure(figsize=(8, 5))
sns.histplot(df['Cost per Unit'], kde=True)
plt.title("Cost per Unit Distribution")
plt.savefig("cost_distribution.png")
plt.show()


plt.figure(figsize=(10, 6))
sns.barplot(x='Supplier Name', y='Rating', data=df)
plt.xticks(rotation=45)
plt.title("Supplier Ratings")
plt.tight_layout()
plt.savefig("supplier_ratings.png")
plt.show()
