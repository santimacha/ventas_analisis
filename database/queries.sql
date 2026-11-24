USE ventas_db;

SELECT COUNT(*) pedidos, COUNT(DISTINCT customer_id) clientes,
       ROUND(SUM(sales),2) ventas, ROUND(SUM(profit),2) ganancia,
       ROUND(AVG(sales),2) ticket_promedio FROM orders;

SELECT category, ROUND(SUM(sales),2) ventas, ROUND(SUM(profit),2) ganancia,
       ROUND(SUM(profit)/SUM(sales),3) margen
FROM orders GROUP BY category ORDER BY ganancia DESC;

SELECT region, ROUND(SUM(profit),2) ganancia FROM orders GROUP BY region ORDER BY ganancia DESC;
SELECT segment, COUNT(*) pedidos, ROUND(SUM(sales),2) ventas FROM orders GROUP BY segment;

SELECT product_name, ROUND(SUM(profit),2) ganancia FROM orders
GROUP BY product_name ORDER BY ganancia DESC LIMIT 10;

SELECT DATE_FORMAT(order_date,'%Y-%m') mes, ROUND(SUM(sales),2) ventas
FROM orders GROUP BY mes ORDER BY mes;

SELECT YEAR(order_date) anio, ROUND(SUM(sales),2) ventas FROM orders GROUP BY anio;

SELECT ship_mode, ROUND(AVG(DATEDIFF(ship_date, order_date)),1) dias_promedio
FROM orders GROUP BY ship_mode;

SELECT discount, COUNT(*) pedidos, ROUND(SUM(profit)/SUM(sales),3) margen
FROM orders GROUP BY discount ORDER BY discount;

SELECT sub_category, ROUND(SUM(profit),2) ganancia FROM orders
GROUP BY sub_category HAVING ganancia < 0;

SELECT COUNT(*) pedidos_con_perdida FROM orders WHERE profit < 0;

SELECT customer_name, ROUND(SUM(sales),2) ventas FROM orders
GROUP BY customer_id, customer_name ORDER BY ventas DESC LIMIT 20;

SELECT COUNT(*) recurrentes FROM
  (SELECT customer_id FROM orders GROUP BY customer_id HAVING COUNT(*) > 1) t;
