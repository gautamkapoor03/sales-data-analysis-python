import numpy as np
import pandas as pd
df = pd.read_csv('raw-dataset.csv')
print(df.describe())
# remove dublicate
print(df.duplicated().sum())

# data-correction
df['order_date'] = pd.to_datetime(df['order_date'])
# object cleaning
df['region'] = df['region'].str.lower()
df['product'] = df['product'].str.lower()
df['category'] = df['category'].str.lower()

# feature extraction
df['month'] = df['order_date'].dt.month_name()
df['month']=  df['month'].str.lower()

df['revenue'] =( df['unit_price'] * df['quantity'] )

df['sales_type'] = np.where(df['revenue']>500 , 'high','low') 
df['order_type'] = np.where (df['quantity']>5 , 'bulk','low')
df['price_category'] = np.where(df['unit_price']<150 , 'low','high') 

# print(df.info())


# EDA

# 1. Total Revenue 
total_revenue = df['revenue'].sum()
sales_by_region =  df.groupby('region')['revenue'].sum()
sales_by_category = df.groupby('category')['revenue'].sum()
top_products = df.groupby('product')['revenue'].sum().sort_values(ascending=False).head(10)
monthy_sales = df.groupby('month')['revenue'].sum()
price_category_analysis  = df.groupby('price_category')['revenue'].sum()
print(top_products)


# file csv
df.to_excel('sales_analysis_in.and.out.xlsx' , index=False)

with pd.ExcelWriter('sales_analysis_report.xlsx') as writer:
     sales_by_region.to_excel(writer, sheet_name='Region Sales')
     sales_by_category.to_excel(writer, sheet_name='Category Sales')
     monthy_sales.to_excel(writer, sheet_name='Monthly Sales')
     top_products.to_excel(writer, sheet_name='Top Products')