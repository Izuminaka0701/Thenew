import { useEffect, useState } from "react";

export default function Dashboard() {
  const [contracts, setContracts] = useState<any[]>([]);

  useEffect(() => {
    fetch("/api/contracts")
      .then(res => res.json())
      .then(setContracts);
  }, []);

  return (
    <div className="p-6">
      <h1 className="text-xl font-bold">Danh sách hợp đồng</h1>
      <table className="table-auto w-full mt-4 border">
        <thead>
          <tr className="bg-gray-100">
            <th>ID</th><th>Tên</th><th>Ngày tạo</th><th>Trạng thái</th><th>Action</th>
          </tr>
        </thead>
        <tbody>
          {contracts.map(c => (
            <tr key={c.id} className="border-b">
              <td>{c.id}</td>
              <td>{c.title}</td>
              <td>{new Date(c.created_at).toLocaleString()}</td>
              <td>{c.status}</td>
              <td>
                <a href={`/contracts/${c.id}`} className="text-blue-600">Xem</a>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
