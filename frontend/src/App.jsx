import { useEffect, useState } from "react";
import {
  ResponsiveContainer, LineChart, Line, BarChart, Bar, XAxis, YAxis,
  CartesianGrid, Tooltip, Legend, Cell,
} from "recharts";

const usd = (n) => "$" + Number(n).toLocaleString("en-US", { maximumFractionDigits: 0 });
const ENDPOINTS = ["kpis", "ventas-mes", "categorias", "regiones", "descuentos", "top-productos", "top-clientes"];

export default function App() {
  const [anio, setAnio] = useState(0);
  const [d, setD] = useState(null);
  const [error, setError] = useState("");

  // cada vez que cambia el año, hace que pida los datos a la api 
  useEffect(() => {
    setError("");
    Promise.all(ENDPOINTS.map((e) => fetch(`/api/${e}?anio=${anio}`).then((r) => r.json())))
      .then((res) => setD(Object.fromEntries(ENDPOINTS.map((e, i) => [e, res[i]]))))
      .catch(() => setError("No se pudo conectar con la API. ¿Está corriendo Flask (python app.py)?"));
  }, [anio]);

  if (error) return <div className="wrap"><div className="card">{error}</div></div>;
  if (!d) return <div className="wrap">Cargando…</div>;

  const k = d["kpis"];
  const tarjetas = [
    ["Ventas", usd(k.ventas)], ["Ganancia", usd(k.ganancia)], ["Margen", k.margen + "%"],
    ["Pedidos", k.pedidos.toLocaleString()], ["Clientes", k.clientes], ["Ticket promedio", usd(k.ticket)],
    ["Pedidos con pérdida", k.perdidas],
  ];

  return (
    <div className="wrap">
      <header>
        <h1>📊 Dashboard de Ventas</h1>
        <select value={anio} onChange={(e) => setAnio(Number(e.target.value))}>
          <option value={0}>Todos los años</option>
          <option value={2023}>2023</option>
          <option value={2024}>2024</option>
        </select>
      </header>

      <div className="kpis">
        {tarjetas.map(([t, v]) => (
          <div className="card kpi" key={t}><small>{t}</small><b>{v}</b></div>
        ))}
      </div>

      <div className="grid">
        <div className="card" style={{ gridColumn: "1 / -1" }}>
          <h3>Ventas y ganancia por mes</h3>
          <ResponsiveContainer width="100%" height={280}>
            <LineChart data={d["ventas-mes"]}>
              <CartesianGrid strokeDasharray="3 3" /><XAxis dataKey="mes" /><YAxis tickFormatter={usd} />
              <Tooltip formatter={usd} /><Legend />
              <Line dataKey="ventas" stroke="#2563eb" strokeWidth={2} dot={false} />
              <Line dataKey="ganancia" stroke="#16a34a" strokeWidth={2} dot={false} />
            </LineChart>
          </ResponsiveContainer>
        </div>

        {[["Por categoría", "categorias"], ["Por región", "regiones"]].map(([t, key]) => (
          <div className="card" key={key}>
            <h3>{t}</h3>
            <ResponsiveContainer width="100%" height={240}>
              <BarChart data={d[key]}>
                <CartesianGrid strokeDasharray="3 3" /><XAxis dataKey="nombre" /><YAxis tickFormatter={usd} />
                <Tooltip formatter={usd} /><Legend />
                <Bar dataKey="ventas" fill="#2563eb" /><Bar dataKey="ganancia" fill="#16a34a" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        ))}

        <div className="card">
          <h3>Margen según el descuento aplicado (%)</h3>
          <ResponsiveContainer width="100%" height={240}>
            <BarChart data={d["descuentos"]}>
              <CartesianGrid strokeDasharray="3 3" /><XAxis dataKey="descuento" /><YAxis />
              <Tooltip /><Bar dataKey="margen">
                {d["descuentos"].map((r, i) => <Cell key={i} fill={r.margen < 0 ? "#dc2626" : "#16a34a"} />)}
              </Bar>
            </BarChart>
          </ResponsiveContainer>
          <p className="nota">En rojo: descuentos con los que la empresa pierde dinero.</p>
        </div>

        <div className="card">
          <h3>Top 10 productos por ganancia</h3>
          <table>
            <thead><tr><th>Producto</th><th className="n">Ventas</th><th className="n">Ganancia</th></tr></thead>
            <tbody>{d["top-productos"].map((p) => (
              <tr key={p.producto}><td>{p.producto}</td><td className="n">{usd(p.ventas)}</td><td className="n">{usd(p.ganancia)}</td></tr>
            ))}</tbody>
          </table>
        </div>

        <div className="card">
          <h3>Top 10 clientes</h3>
          <table>
            <thead><tr><th>Cliente</th><th className="n">Pedidos</th><th className="n">Ventas</th></tr></thead>
            <tbody>{d["top-clientes"].map((c) => (
              <tr key={c.cliente}><td>{c.cliente}</td><td className="n">{c.pedidos}</td><td className="n">{usd(c.ventas)}</td></tr>
            ))}</tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
