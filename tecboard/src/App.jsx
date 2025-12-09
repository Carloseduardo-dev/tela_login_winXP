import "./App.css";
import { FormularioDeEvento } from "./components/FormularioDeEvento";

// No React componentes são FUNÇÕES javascript
function App() {
  return (
    <main>
      <header>
        <img src="/logo.png" alt="" />
      </header>
      <section>
        <img src="/banner.png" alt="" />
      </section>
      <FormularioDeEvento />
    </main>
  );
}

export default App;