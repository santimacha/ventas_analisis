"""Carga el CSV a MySQL. Ejecuta ANTES database/schema.sql en Workbench."""
import pandas as pd
from sqlalchemy import create_engine, text
from config import DB_URL

df = pd.read_csv("../database/sales-orders-10000.csv")
df["order_date"] = pd.to_datetime(df["order_date"]).dt.date
df["ship_date"] = pd.to_datetime(df["ship_date"]).dt.date

engine = create_engine(DB_URL)
# Vacía la tabla antes de cargar, así el script se puede ejecutar varias veces
with engine.begin() as conn:
    conn.execute(text("TRUNCATE TABLE orders"))
df.to_sql("orders", engine, if_exists="append", index=False, chunksize=1000)
print(f"✅ {len(df):,} filas cargadas en MySQL")
