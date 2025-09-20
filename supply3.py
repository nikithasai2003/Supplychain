import pandas as pd
sales=pd.read_csv("cleaned_sales.csv", parse_dates=["sale_date"])
monthly_sales=sales.groupby(pd.Grouper(key="sale_date",freq="M",))["quantity_sold"].sum().reset_index()
print(monthly_sales.head(30))