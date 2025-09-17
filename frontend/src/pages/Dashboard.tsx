import { useState } from "react";

export default function Dashboard({ onOpen }: { onOpen: (id: string) => void }) {
  const [cid, setCid] = useState("");

  return (
    <div>
      <h2>Dashboard</h2>
      <input
        placeholder="Contract ID"
        value={cid}
        onChange={(e) => setCid(e.target.value)}
      />
      <button onClick={() => cid && onOpen(cid)}>Open</button>
    </div>
  );
}
