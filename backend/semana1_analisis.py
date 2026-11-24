"""
SEMANA 1 - Análisis de ventas con Python y pandas
==================================================
Cómo usar este archivo:
  1. Pon este archivo y sales-orders-10000.csv en la MISMA carpeta.
  2. Instala pandas (una sola vez):   pip install pandas
  3. Ejecuta:                         python semana1_analisis.py

Lee el código de arriba hacia abajo. Cada bloque explica qué hace y por qué.
Al final de cada bloque hay un EJERCICIO para que lo intentes tú solo.
"""

# ---------------------------------------------------------------
# 0. IMPORTAR LIBRERÍAS
# ---------------------------------------------------------------
# pandas es LA herramienta de análisis de datos en Python.
# Por convención se importa con el nombre corto "pd".
import pandas as pd

# Esto solo hace que las tablas se vean completas en la consola
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 30)


def titulo(texto):
    """Imprime un título bonito para separar las secciones."""
    print("\n" + "=" * 60)
    print(texto)
    print("=" * 60)



df = pd.read_csv("../database/sales-orders-10000.csv")

titulo("1. PRIMER VISTAZO A LOS DATOS")

print("Filas y columnas:", df.shape)

print("\nPrimeras 5 filas:")
print(df.head(5))

print("\nTipos de datos:")
df.info()


titulo("2. LIMPIEZA")

print("Valores vacíos por columna:")
print(df.isna().sum()) 


print("\nPedidos duplicados:", df["order_id"].duplicated().sum())


df["order_date"] = pd.to_datetime(df["order_date"])
df["ship_date"] = pd.to_datetime(df["ship_date"])


df["anio"] = df["order_date"].dt.year           
df["mes"] = df["order_date"].dt.month           
df["dias_envio"] = (df["ship_date"] - df["order_date"]).dt.days
df["margen"] = df["profit"] / df["sales"]        

print("\nColumnas nuevas creadas:")
print(df[["order_date", "anio", "mes", "dias_envio", "margen"]].head())


titulo("3. NIVEL 1: PREGUNTAS BÁSICAS")


total_pedidos = len(df)                        
clientes_unicos = df["customer_id"].nunique() 
print(f"1) Pedidos: {total_pedidos:,} | Clientes únicos: {clientes_unicos:,}")


ventas_total = df["sales"].sum()
ganancia_total = df["profit"].sum()
print(f"2) Ventas totales:   ${ventas_total:,.2f}")
print(f"   Ganancia total:   ${ganancia_total:,.2f}")
print(f"   Margen global:    {ganancia_total / ventas_total:.1%}")


print(f"3) Valor promedio por pedido: ${df['sales'].mean():,.2f}")
print(f"   Mediana por pedido:        ${df['sales'].median():,.2f}")

print(f"4) Desde {df['order_date'].min().date()} hasta {df['order_date'].max().date()}")


print("\nResumen estadístico:")
print(df[["quantity", "unit_price", "discount", "sales", "profit"]].describe().round(2))


titulo("4. NIVEL 2: AGRUPAR Y COMPARAR")


print("5) Por categoría:")
por_categoria = (
    df.groupby("category")[["sales", "profit"]]
    .sum()                              
    .assign(margen=lambda t: t["profit"] / t["sales"])  
    .sort_values("profit", ascending=False)             
    .round(2)
)
print(por_categoria)


print("\n6) Por región:")
por_region = (
    df.groupby("region")[["sales", "profit"]]
    .sum()
    .assign(margen=lambda t: t["profit"] / t["sales"])
    .sort_values("profit", ascending=False)
    .round(2)
)
print(por_region)


print("\n7) Por segmento:")
por_segmento = (
    df.groupby("segment")
    .agg(                              
        pedidos=("order_id", "count"),
        ventas=("sales", "sum"),
        ganancia=("profit", "sum"),
        ticket_promedio=("sales", "mean"),
    )
    .round(2)
    .sort_values("ventas", ascending=False)
)
print(por_segmento)


print("\n8a) Top 10 productos por VENTAS:")
print(df.groupby("product_name")["sales"].sum().nlargest(10).round(2))

print("\n8b) Top 10 productos por GANANCIA:")
print(df.groupby("product_name")["profit"].sum().nlargest(10).round(2))


print("\n9) Modo de envío (cantidad de pedidos y % del total):")
modos = df["ship_mode"].value_counts()   # value_counts cuenta repeticiones
print(pd.DataFrame({"pedidos": modos, "porcentaje": (modos / len(df)).round(3)}))


titulo("BONUS: ¿LOS DESCUENTOS DESTRUYEN LA GANANCIA?")


por_descuento = (
    df.groupby("discount")
    .agg(
        pedidos=("order_id", "count"),
        ventas=("sales", "sum"),
        ganancia=("profit", "sum"),
    )
    .assign(margen=lambda t: (t["ganancia"] / t["ventas"]).round(3))
    .round(2)
)
print(por_descuento)

pedidos_con_perdida = (df["profit"] < 0).sum()
print(f"\nPedidos con pérdida: {pedidos_con_perdida:,} "
      f"({pedidos_con_perdida / len(df):.1%} del total)")


