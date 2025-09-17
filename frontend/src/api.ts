const BASE = import.meta.env.VITE_API_BASE || "http://localhost:8000";

export interface Contract {
  id: string;
  file_name: string;
  file_path: string;
  description?: string;
  created_at: string;
  signatures?: Signature[];
}

export interface Signature {
  id: number;
  signer_name: string;
  organization: string;
  signature_type: string;
  file_hash: string;
  signature: string;
  public_key: string;
  created_at: string;
}

export async function uploadContract(file: File, description = "") {
  const fd = new FormData();
  fd.append("file", file);
  fd.append("description", description);
  const res = await fetch(`${BASE}/upload`, { method: "POST", body: fd });
  if (!res.ok) throw new Error("Upload failed");
  return res.json();
}

export async function signContract(payload: {
  contract_id: string;
  signer_name: string;
  organization: string;
  algorithm: "rsa" | "ecdsa";
}) {
  const fd = new FormData();
  fd.append("contract_id", payload.contract_id);
  fd.append("signer_name", payload.signer_name);
  fd.append("organization", payload.organization);
  fd.append("algorithm", payload.algorithm);
  const res = await fetch(`${BASE}/sign`, { method: "POST", body: fd });
  if (!res.ok) throw new Error("Sign failed");
  return res.json();
}

export async function getContract(contract_id: string): Promise<Contract> {
  const res = await fetch(`${BASE}/contract/${contract_id}`);
  if (!res.ok) throw new Error("Contract not found");
  return res.json();
}

export function downloadSignedUrl(contract_id: string) {
  return `${BASE}/download/${contract_id}`;
}

export async function verifySignature(payload: {
  contract_id: string;
  signature: string;
  public_key: string;
  algorithm: "rsa" | "ecdsa";
}) {
  const fd = new FormData();
  fd.append("cid", payload.contract_id);
  fd.append("sig", payload.signature);
  fd.append("pubkey", payload.public_key);
  fd.append("algo", payload.algorithm);
  const res = await fetch(`${BASE}/verify`, { method: "POST", body: fd });
  if (!res.ok) throw new Error("Verify failed");
  return res.json();
}
