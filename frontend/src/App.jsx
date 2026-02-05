import { useState } from "react";
import Dashboard from "./pages/Dashboard";

function Week1TestConnection() {
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);
  const [data, setData] = useState([]);
  const [error, setError] = useState("");

  const testConnection = async () => {
    setLoading(true);
    setError("");
    setMessage("");

    try {
      const response = await fetch("http://localhost:8000/test");
      if (!response.ok) throw new Error(`Backend returned status ${response.status}`);
      const jsonData = await response.json();

      setMessage(jsonData.message);
      setData(jsonData.sample_data || []);
    } catch (err) {
      setError(`Error: ${err.message}`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 p-4 flex items-center justify-center">
      <div className="w-full max-w-2xl">

        <div className="mb-6 text-center">
          <h1 className="text-4xl font-bold text-gray-800 mb-2">ACE Disposal Tracker</h1>
          <p className="text-gray-600 text-lg">Week 1 Foundation: Testing Backend Connection</p>
        </div>

        <div className="bg-white rounded-lg shadow-lg p-8 mb-6">
          <p className="text-gray-700 mb-6 leading-relaxed">
            Click below to test that the React frontend can communicate with the FastAPI backend.
          </p>

          <button
            onClick={testConnection}
            disabled={loading}
            className={`w-full py-3 px-6 rounded-lg font-semibold text-white mb-6 transition-all ${
              loading ? "bg-gray-400 cursor-not-allowed" : "bg-blue-600 hover:bg-blue-700"
            }`}
          >
            {loading ? "Testing..." : "Test Connection"}
          </button>

          {message && (
            <div className="bg-green-50 border-l-4 border-green-500 p-4 mb-4 rounded">
              <p className="text-green-800 font-semibold">Success</p>
              <p className="text-green-700">{message}</p>
            </div>
          )}

          {error && (
            <div className="bg-red-50 border-l-4 border-red-500 p-4 mb-4 rounded">
              <p className="text-red-800 font-semibold">Error</p>
              <p className="text-red-700">{error}</p>
            </div>
          )}

          {data.length > 0 && (
            <div className="mt-6">
              <h3 className="text-xl font-bold text-gray-800 mb-4">Sample Data</h3>
              <div className="space-y-3">
                {data.map((item, index) => (
                  <div key={index} className="bg-gray-50 border border-gray-200 rounded-lg p-4">
                    <p className="font-semibold text-gray-800">{item.address}</p>
                    <p className="text-sm text-gray-600">
                      Status: <span className="font-medium">{item.status}</span>
                    </p>
                    {item.notes && <p className="text-sm text-gray-500 mt-1">{item.notes}</p>}
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>

        <div className="mt-8 text-center text-gray-600 text-sm">
          <p>React + Vite + Tailwind | FastAPI Backend</p>
        </div>
      </div>
    </div>
  );
}

export default function App() {
  const [view, setView] = useState("week1");

  return (
    <div>
      <div className="flex gap-2 p-3 bg-white border-b">
        <button
          className={`px-3 py-2 rounded ${view === "week1" ? "bg-gray-200" : "hover:bg-gray-100"}`}
          onClick={() => setView("week1")}
        >
          Backend Test
        </button>

        <button
          className={`px-3 py-2 rounded ${view === "dashboard" ? "bg-gray-200" : "hover:bg-gray-100"}`}
          onClick={() => setView("dashboard")}
        >
          Dashboard
        </button>
      </div>

      {view === "week1" ? <Week1TestConnection /> : <Dashboard />}
    </div>
  );
}
