import { useEffect, useState } from "react";
import "./App.css";

function App() {
  const [data, setData] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/surge/all")
      .then((res) => res.json())
      .then((res) => setData(res.data))
      .catch((err) => console.error(err));
  }, []);

  return (
    <div className="container">
      <h1 className="title">🚀 Surge Pricing Dashboard</h1>

      <div className="card-container">
        {data.map((item, index) => (
          <div className="card" key={index}>
            <h2>{item.zone}</h2>
            <p><strong>Demand:</strong> {item.demand}</p>
            <p><strong>Supply:</strong> {item.supply}</p>
            <p><strong>Multiplier:</strong> {item.surge_multiplier}</p>
          </div>
        ))}
      </div>
    </div>
  );
}

export default App;