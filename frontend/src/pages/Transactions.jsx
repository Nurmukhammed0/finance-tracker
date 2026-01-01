import { useEffect, useState } from "react";
import api from "../api/api";

export default function Transactions() {
  const [items, setItems] = useState([]);
  const [amount, setAmount] = useState("");

  useEffect(() => {
    api.get("/transactions").then((res) => setItems(res.data));
  }, []);

  const add = async () => {
    await api.post("/transactions", {
      amount: Number(amount),
      type: "expense",
      category_id: 1
    });
    const res = await api.get("/transactions");
    setItems(res.data);
  };

  return (
    <div>
      <h2>Transactions</h2>
      <input
        placeholder="Amount"
        onChange={(e) => setAmount(e.target.value)}
      />
      <button onClick={add}>Add</button>

      <ul>
        {items.map((t) => (
          <li key={t.id}>
            {t.amount} — {t.type}
          </li>
        ))}
      </ul>
    </div>
  );
}
