import { useEffect, useState } from "react";
import { type Contract, getContract, signContract, downloadSignedUrl } from "../api";

export default function ContractDetail({
  contractId,
  onBack,
}: {
  contractId: string;
  onBack: () => void;
}) {
  const [contract, setContract] = useState<Contract | null>(null);
  const [signer, setSigner] = useState("");
  const [org, setOrg] = useState("");
  const [algo, setAlgo] = useState<"rsa" | "ecdsa">("rsa");

  useEffect(() => {
    getContract(contractId).then(setContract).catch(console.error);
  }, [contractId]);

  async function handleSign() {
    const res = await signContract({
      contract_id: contractId,
      signer_name: signer,
      organization: org,
      algorithm: algo,
    });
    alert("Signed: " + res.signed_pdf);
    const fresh = await getContract(contractId);
    setContract(fresh);
  }

  function handleDownload() {
    window.open(downloadSignedUrl(contractId), "_blank");
  }

  return (
    <div>
      <button onClick={onBack}>← Back</button>
      <h2>Contract {contractId}</h2>
      {contract && (
        <>
          <p>File: {contract.file_name}</p>
          <p>Description: {contract.description}</p>
          <button onClick={handleDownload}>Download Signed PDF</button>

          <h3>Sign</h3>
          <input
            placeholder="Signer name"
            value={signer}
            onChange={(e) => setSigner(e.target.value)}
          />
          <input
            placeholder="Organization"
            value={org}
            onChange={(e) => setOrg(e.target.value)}
          />
          <select
            aria-label="Signature algorithm"
            value={algo}
            onChange={(e) => setAlgo(e.target.value as "rsa" | "ecdsa")}
          >
            <option value="rsa">RSA-PSS</option>
            <option value="ecdsa">ECDSA</option>
          </select>
          <button onClick={handleSign}>Sign</button>

          <h3>Signatures</h3>
          {contract.signatures?.length ? (
            <ul>
              {contract.signatures.map((s) => (
                <li key={s.id}>
                  {s.signer_name} ({s.signature_type}) —{" "}
                  {new Date(s.created_at).toLocaleString()}
                </li>
              ))}
            </ul>
          ) : (
            <p>No signatures</p>
          )}
        </>
      )}
    </div>
  );
}
