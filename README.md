# Dashboard de Ventas: explicación del proyecto

## Objetivo

El proyecto analiza el historial de ventas de una empresa para responder preguntas de negocio: cuánto se vende, qué tan rentable es cada categoría, región o cliente, y dónde se está perdiendo dinero. Los resultados se presentan en un dashboard web interactivo.

## Datos utilizados

El dataset contiene **10,000 pedidos** entre enero de 2023 y diciembre de 2024, de **800 clientes** en **29 estados**, con **56 productos** agrupados en 3 categorías (Technology, Furniture y Office Supplies). Cada registro incluye fecha, cliente, ubicación, producto, cantidad, descuento, ventas, costo y ganancia.

Antes de analizar, verifiqué la calidad de los datos: no hay valores nulos ni pedidos duplicados, y las fechas se convirtieron a formato de fecha para poder calcular tiempos de envío y tendencias mensuales.

## Arquitectura

El proyecto tiene cuatro capas:

```
CSV  →  MySQL  →  API (Flask)  →  React (dashboard)
```

1. **MySQL:** los datos se cargan en una tabla (`orders`) con tipos de datos definidos (fechas, decimales, texto) e índices en las columnas más consultadas.
2. **Python (pandas):** carga el CSV a la base de datos y se usó también para el análisis exploratorio.
3. **API con Flask:** expone 7 endpoints. Cada uno ejecuta una consulta SQL con agregaciones (`GROUP BY`, `SUM`, `AVG`) y devuelve el resultado en JSON.
4. **React con Recharts:** consume la API y muestra indicadores, gráficas y tablas. Incluye un filtro por año que recalcula todo el dashboard.

Separar el proyecto en capas permite que cada parte cumpla una sola función: almacenar, procesar o presentar los datos. Así es más fácil de mantener y de ampliar.

## Análisis realizado

El análisis se organizó en cinco niveles:

- **Exploración:** totales de ventas, ganancia, pedidos y clientes, y ticket promedio.
- **Comparación por grupos:** categoría, región, segmento de cliente, producto y modo de envío.
- **Análisis temporal:** evolución mensual, comparación 2023 vs 2024 y tiempos de envío.
- **Detección de problemas:** pedidos con pérdida y efecto de los descuentos sobre el margen.
- **Clientes:** ranking de compradores y concentración de ventas.

Las mismas preguntas se resolvieron con SQL y con pandas, para comparar ambos enfoques y validar que los resultados coincidieran.

## Resultados principales

| Indicador | Valor |
|---|---|
| Ventas totales | ≈ $10.0 millones |
| Ganancia total | ≈ $2.32 millones |
| Margen global | 23.2% |
| Ticket promedio / mediana | $1,000 / $229 |
| Pedidos con pérdida | 853 (8.5%) |

**1. Los descuentos altos eliminan la rentabilidad.** Es el hallazgo más relevante:

| Descuento | Margen |
|---|---|
| 0% | 30.9% |
| 20% | 13.2% |
| 30% | 0.7% |
| 40% | -13.3% |
| 50% | -35.8% |

Desde el 30% de descuento la empresa prácticamente deja de ganar, y con 40% o 50% pierde dinero en cada venta.

**2. Technology concentra las ventas, Office Supplies tiene mejor margen.** Technology aporta cerca del 69% de las ventas, pero Office Supplies tiene el margen más alto (28%, frente a 23% de Technology y 21% de Furniture).

**3. El promedio no representa al pedido típico.** El ticket promedio ($1,000) es mucho mayor que la mediana ($229) porque unos pocos pedidos grandes elevan el promedio.

**4. Las regiones tienen un desempeño similar.** Todas están entre 23% y 24% de margen. South vende más, pero no es proporcionalmente más rentable.

**5. Crecimiento moderado.** Las ventas pasaron de $4.92M a $5.08M entre 2023 y 2024, un aumento cercano al 3.4%.

**6. Ventas concentradas en pocos clientes.** El 20% de los clientes genera alrededor del 43% de las ventas.

## Recomendaciones

- **Limitar los descuentos** a un máximo cercano al 20%, o exigir aprobación para descuentos mayores.
- **Impulsar Office Supplies**, que tiene el mejor margen, sin descuidar Technology, que genera el mayor volumen.
- **Fidelizar al 20% de clientes clave**, porque concentran gran parte de los ingresos.
- **Revisar los productos con mucha venta y poca ganancia** para ajustar precios o costos.

## Limitaciones y próximos pasos

- Los datos son de una sola empresa y de dos años, por lo que no se pueden generalizar ni medir estacionalidad de largo plazo.
- El análisis muestra relaciones, no causas: por ejemplo, no se puede afirmar que los descuentos *causan* la pérdida sin un análisis más detallado.
- Como mejoras futuras: análisis por estado y ciudad, segmentación de clientes por frecuencia y valor (RFM) y una proyección de ventas con un modelo de regresión.

## Preguntas frecuentes

**¿Por qué usar una base de datos si ya existe el CSV?**
Porque permite consultar los datos de forma rápida, ordenada y por varios usuarios. Es lo que se usa en un entorno real.

**¿Qué es el margen?**
Es la ganancia dividida entre las ventas. Indica cuánto gana la empresa por cada dólar vendido.

**¿Para qué sirve la API?**
Es el intermedio entre la base de datos y la página web. React no se conecta directo a MySQL, así que le pide los datos a la API.

**¿Por qué mediana y no solo promedio?**
Porque la mediana no se distorsiona con valores extremos y representa mejor lo habitual.

**¿Qué mejorarías?**
Agregaría segmentación de clientes, análisis geográfico y proyección de ventas, y buscaría explicar por qué se aplican descuentos tan altos.