import { useState } from "react";
import Login from "./pages/Login";
import Transactions from "./pages/Transactions";

function App() {
  const [auth, setAuth] = useState(!!localStorage.getItem("token"));

  return auth ? <Transactions /> : <Login onLogin={() => setAuth(true)} />;
}

export default App;
