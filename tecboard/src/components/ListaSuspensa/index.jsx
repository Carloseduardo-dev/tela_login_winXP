import { useState } from "react";
import { Label } from "../Label";
import "./lista-suspensa-style.css";

export function ListaSuspensa() {
  const [evento, setEvento] = useState("");

  const eventos = [
    {
      id: 0,
      nome: "Inteligencia artificial",},
    {
      id: 1,
      nome: "Arquitetuta de software",
    },
    {
      id: 2,
      nome: "Fundamentos de Redes",
    },
    {
      id: 3,
      nome: "Power BI",
    },
    {
      id: 4,
      nome: "Drive domain designer",
    },
    {
      id: 5,
      nome: "Sistemas operacionais",
    },
  ];

  // const handleEventos = eventos.find(e => e.id === Number(setEvento(evento));

  return (
    <div>
      <Label htmlFor="lista-suspensa-form">Tema do evento:</Label>
      <select
      value={evento}
      onChange={(e) => setEvento(e.target.value)}
      className="lista-suspensa-form">
        <option value="">Selecione uma opção</option>
        {eventos.map((eventos) => (
          <option value={eventos.nome}>
            {evento}
          </option>
        ))}
      </select>
    </div>
  );
}
