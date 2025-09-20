import pandas as pd
import numpy as np

sales = pd.read_csv("sales_data-2.csv")
inventory = pd.read_csv("inventory_data.csv")
suppliers = pd.read_csv("suppliers_data.csv")
po = pd.read_csv("purchase_orders_data.csv")


def clean_cols(df):
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    return df

sales = clean_cols(sales)
inventory = clean_cols(inventory)
suppliers = clean_cols(suppliers)
po = clean_cols(po)

if "sale_date" in sales.columns:
    sales["sale_date"] = pd.to_datetime(sales["sale_date"], errors="coerce")
if "quantity_sold" in sales.columns:
    sales["quantity_sold"] = pd.to_numeric(sales["quantity_sold"], errors="coerce").fillna(0)
if "revenue" in sales.columns:
    sales["revenue"] = pd.to_numeric(sales["revenue"], errors="coerce").fillna(0)


if "stock_level" in inventory.columns and "reorder_level" in inventory.columns:
    inventory["below_reorder"] = inventory["stock_level"] < inventory["reorder_level"]

if "lead_time" in suppliers.columns:
    suppliers["lead_time"] = pd.to_numeric(suppliers["lead_time"], errors="coerce")


date_cols = [c for c in po.columns if "date" in c]
if len(date_cols) >= 2:
    po[date_cols[0]] = pd.to_datetime(po[date_cols[0]], errors="coerce")
    po[date_cols[1]] = pd.to_datetime(po[date_cols[1]], errors="coerce")
    po["transit_days"] = (po[date_cols[1]] - po[date_cols[0]]).dt.days


sales.to_csv("cleaned_sales.csv", index=False)
inventory.to_csv("cleaned_inventory.csv", index=False)
suppliers.to_csv("cleaned_suppliers.csv", index=False)
po.to_csv("cleaned_purchase_orders.csv", index=False)

print("✅ Cleaned files saved: cleaned_sales.csv, cleaned_inventory.csv, cleaned_suppliers.csv, cleaned_purchase_orders.csv")
