import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


import pandas as pd

df = pd.read_csv(r"C:\Users\Minus\Downloads\python tutorial\shoes_sales_dataset.csv")


# Load the dataset using pandas and inspect basic structure (head(), shape, columns).
print(df.head())
print(df.shape)
print(df.columns)

# Check data types and convert columns (e.g., date to datetime, category to object).
print(df.dtypes)

# Convert column types if needed
# Convert column types if needed
# Example: converting date column

df['Date'] = pd.to_datetime(df['Date'])

# Example: converting category column
df['Brand'] = df['Brand'].astype('object') # key error 'catogory'

print(df.dtypes)


# Identify missing values and handle them (drop or impute).


# Check missing values
print(df.isnull().sum())

# Drop missing values
df_drop = df.dropna()

# OR fill numerical missing values with mean
df['Revenue_USD'] = df['Revenue_USD'].fillna(df['Revenue_USD'].mean())#key error 'sales'

# Fill categorical missing values with mode
df['Brand'] = df['Brand'].fillna(df['Brand'].mode()[0])# key error 'catogory'


# Detect and remove duplicate records.
print("Duplicates:", df.duplicated().sum())

df = df.drop_duplicates()

# Generate summary statistics using .describe() to understand distributions.
print(df.describe())


# Analyze individual features (histograms for numerical, count plots for categorical).
# Histogram for numerical column
df['Revenue_USD'].hist()#key error 'sales'
plt.title("Revenue Distribution")#key error 'sales'
plt.xlabel("Revenue_USD")#key error 'sales'
plt.ylabel("Frequency")
plt.show()

# Count plot for categorical column
df['Brand'].value_counts().plot(kind='bar')# key error 'catogory'
plt.title("Brand Count")# key error 'catogory'
plt.xlabel("Brand")# key error 'catogory'
plt.ylabel("Count")
plt.show()


# Identify outliers using boxplots or IQR method.

# Boxplot
# plt.boxplot(df['Sales'])
plt.title("Boxplot of Revenue")
plt.show()



# IQR Method
Q1 = df['Revenue_USD'].quantile(0.25)#key error 'sales'
Q3 = df['Revenue_USD'].quantile(0.75)#key error 'sales'

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

# Remove outliers
df = df[(df['Revenue_USD'] >= lower) & (df['Revenue_USD'] <= upper)]#key error 'sales'

# Perform bivariate analysis (e.g., scatter plots, groupby comparisons).

#  Scatter plot
plt.scatter(df['Advertising'], df['Revenue_USD'])#key error 'sales'
plt.xlabel("Advertising")
plt.ylabel("Revenue_USD")#key error 'sales'
plt.title("Advertising vs Revenue_USD")#key error 'sales'
plt.show()

# Groupby comparison
print(df.groupby('Brand')['Revenue_USD'].mean())#key error 'sales' and 'catogory'


# Create correlation matrix to find relationships between variables.

corr = df.corr(numeric_only=True)

print(corr)

plt.imshow(corr, cmap='coolwarm')
plt.colorbar()
plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
plt.yticks(range(len(corr.columns)), corr.columns)
plt.title("Correlation Matrix")
plt.show()



# 11. Key Insights


print("""
Key Insights:
1. Checked dataset structure and cleaned missing data.
2. Removed duplicate records and outliers.
3. Numerical distributions were analyzed using histograms.
4. Category frequencies were analyzed using bar charts.
5. Scatter plots helped identify relationships between variables.
6. Correlation matrix showed strong and weak relationships.
7. Groupby analysis helped compare category-wise performance.
8. sales and catogry keyword error bcouse keyword is not found in the data.
9. using sales as revenue and catogary as brand can resolve problem.           
""")








