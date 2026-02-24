import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("sales_data.csv")

df['Order Date'] = pd.to_datetime(df['Order Date'])
df.dropna(inplace=True)

df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month
df['Month_Name'] = df['Order Date'].dt.month_name()

monthly_sales = df.groupby(['Year','Month'])['Sales'].sum().reset_index()
sns.lineplot(data=monthly_sales, x='Month', y='Sales', hue='Year', marker='o')
plt.title("Monthly Sales Trend")
plt.show()

seasonal_sales = df.groupby('Month_Name')['Sales'].sum().reset_index()
sns.barplot(data=seasonal_sales, x='Month_Name', y='Sales')
plt.xticks(rotation=45)
plt.title("Seasonal Sales Pattern")
plt.show()

product_sales = df.groupby('Product')['Sales'].sum().reset_index().sort_values(by='Sales', ascending=False)
sns.barplot(data=product_sales.head(10), x='Sales', y='Product')
plt.title("Top 10 Products")
plt.show()
