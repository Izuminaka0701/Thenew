import { useState } from "react";
import { uploadContract } from "../api";

export default function UploadPage({ onUploaded }: { onUploaded: (id: string) => void }) {
  const [file, setFile] = useState<File | null>(null);
  const [desc, setDesc] = useState("");
  const [status, setStatus] = useState("");

  async function handleUpload(e: React.FormEvent) {
    e.preventDefault();
    if (!file) return alert("Chọn file");
    try {
      setStatus("Uploading...");
      const res = await uploadContract(file, desc);
      setStatus("Uploaded: " + res.contract_id);
      onUploaded(res.contract_id);
    } catch (err: any) {
      setStatus("Error: " + err.message);
    }
  }

  return (
    <div>
      <h2>Upload Contract</h2>
      <form onSubmit={handleUpload}>
        <label>
          Select contract file:
          <input
            type="file"
            onChange={(e) => setFile(e.target.files?.[0] || null)}
            aria-label="Select contract file"
          />
        </label>
        <textarea
          value={desc}
          onChange={(e) => setDesc(e.target.value)}
          placeholder="Mô tả..."
        />
        <button type="submit">Upload</button>
      </form>
      <div>{status}</div>
    </div>
  );
}
