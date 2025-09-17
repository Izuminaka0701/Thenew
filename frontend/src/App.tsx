import { useState } from "react";
import UploadPage from "./pages/UploadPage";
import Dashboard from "./pages/Dashboard";
import ContractDetail from "./pages/ContractDetail";

export default function App() {
  const [route, setRoute] = useState<"upload" | "dashboard" | "detail">("upload");
  const [selectedId, setSelectedId] = useState<string | null>(null);

  function goDetail(id: string) {
    setSelectedId(id);
    setRoute("detail");
  }

  return (
    <div className="container">
      <header>
        <h1>Contract Signer</h1>
        <nav>
          <button onClick={() => setRoute("upload")}>Upload</button>
          <button onClick={() => setRoute("dashboard")}>Dashboard</button>
        </nav>
      </header>

      {route === "upload" && <UploadPage onUploaded={(id) => goDetail(id)} />}
      {route === "dashboard" && <Dashboard onOpen={goDetail} />}
      {route === "detail" && selectedId && (
        <ContractDetail contractId={selectedId} onBack={() => setRoute("dashboard")} />
      )}
    </div>
  );
}
