"""API Flask: ejecuta consultas SQL y entrega JSON a React"""
from decimal import Decimal
from flask import Flask, jsonify, request
from flask_cors import CORS
from sqlalchemy import create_engine, text
from config import DB_URL

app = Flask(__name__)
CORS(app)
engine = create_engine(DB_URL)


FILTRO = "WHERE (:anio = 0 OR YEAR(order_date) = :anio)"


def consulta(sql, **params):
    """Ejecuta SQL y devuelve lista de diccionarios"""
    with engine.connect() as con:
        filas = con.execute(text(sql), params).mappings().all()
    return [{k: float(v) if isinstance(v, Decimal) else v for k, v in f.items()} for f in filas]


def anio():
    return request.args.get("anio", 0, type=int)


@app.get("/api/kpis")
def kpis():
    return jsonify(consulta(f"""
        SELECT COUNT(*) pedidos, COUNT(DISTINCT customer_id) clientes,
               ROUND(SUM(sales),2) ventas, ROUND(SUM(profit),2) ganancia,
               ROUND(SUM(profit)/SUM(sales)*100,1) margen,
               ROUND(AVG(sales),2) ticket, SUM(profit < 0) perdidas
        FROM orders {FILTRO}""", anio=anio())[0])


@app.get("/api/ventas-mes")
def ventas_mes():
    return jsonify(consulta(f"""
        SELECT DATE_FORMAT(order_date,'%Y-%m') mes,
               ROUND(SUM(sales),2) ventas, ROUND(SUM(profit),2) ganancia
        FROM orders {FILTRO} GROUP BY mes ORDER BY mes""", anio=anio()))


@app.get("/api/categorias")
def categorias():
    return jsonify(consulta(f"""
        SELECT category nombre, ROUND(SUM(sales),2) ventas, ROUND(SUM(profit),2) ganancia
        FROM orders {FILTRO} GROUP BY category ORDER BY ventas DESC""", anio=anio()))


@app.get("/api/regiones")
def regiones():
    return jsonify(consulta(f"""
        SELECT region nombre, ROUND(SUM(sales),2) ventas, ROUND(SUM(profit),2) ganancia
        FROM orders {FILTRO} GROUP BY region ORDER BY ventas DESC""", anio=anio()))


@app.get("/api/descuentos")
def descuentos():
    return jsonify(consulta(f"""
        SELECT CONCAT(ROUND(discount*100),'%') descuento, COUNT(*) pedidos,
               ROUND(SUM(profit)/SUM(sales)*100,1) margen
        FROM orders {FILTRO} GROUP BY discount ORDER BY discount""", anio=anio()))


@app.get("/api/top-productos")
def top_productos():
    return jsonify(consulta(f"""
        SELECT product_name producto, ROUND(SUM(sales),2) ventas, ROUND(SUM(profit),2) ganancia
        FROM orders {FILTRO} GROUP BY product_name ORDER BY ganancia DESC LIMIT 10""", anio=anio()))


@app.get("/api/top-clientes")
def top_clientes():
    return jsonify(consulta(f"""
        SELECT customer_name cliente, COUNT(*) pedidos, ROUND(SUM(sales),2) ventas
        FROM orders {FILTRO} GROUP BY customer_id, customer_name
        ORDER BY ventas DESC LIMIT 10""", anio=anio()))


if __name__ == "__main__":
    app.run(port=5000, debug=True)
