import pandas as pd
from sqlalchemy import create_engine, text

engine = create_engine("mysql+pymysql://root:9164450087@localhost/supply_chain")

csv_to_table = {
    "cleaned_sales.csv": "sales",
    "cleaned_inventory.csv": "inventory",
    "cleaned_suppliers.csv": "suppliers",
    "cleaned_purchase_orders.csv": "purchase_orders"
}

results = []

with engine.connect() as conn:
    for csv_file, table_name in csv_to_table.items():
        try:
            df = pd.read_csv(csv_file)
            csv_count = len(df)

            sql_query = text(f"SELECT COUNT(*) AS cnt FROM `{table_name}`")
            sql_count = conn.execute(sql_query).scalar()

            status = "MATCH" if csv_count == sql_count else " MISMATCH"
            results.append([table_name, csv_count, sql_count, status])

        except FileNotFoundError:
            results.append([table_name, "CSV NOT FOUND", "-", " ERROR"])
        except Exception as e:
            results.append([table_name, csv_count if 'csv_count' in locals() else "-", "-", f"❌ ERROR: {str(e)}"])

summary = pd.DataFrame(results, columns=["Table", "CSV Rows", "SQL Rows", "Status"])
print(summary.to_string(index=False))
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("mysql+pymysql://root:9164450087@localhost/supply_chain")

df = pd.read_csv("cleaned_sales.csv")


df.to_sql("sales", con=engine, if_exists="replace", index=False)
