import { useState } from "react";

export default function Dashboard() {
  const [active, setActive] = useState("Dashboard");

  return (
    <div className="min-h-screen bg-gray-50 text-gray-900">
      <header className="flex items-center justify-between px-6 py-4 bg-white border-b">
        <h1 className="text-lg font-semibold">ACE Disposal Tracker</h1>
        <p className="text-sm text-gray-600">{active}</p>
      </header>

      <div className="flex">
        <aside className="w-64 bg-white border-r min-h-[calc(100vh-65px)] p-4">
          <nav className="space-y-2">
            {["Dashboard", "Pickups", "Reports", "Settings"].map((item) => (
              <button
                key={item}
                onClick={() => setActive(item)}
                className={`w-full text-left px-3 py-2 rounded ${
                  active === item ? "bg-gray-200 font-medium" : "hover:bg-gray-100"
                }`}
              >
                {item}
              </button>
            ))}
          </nav>
        </aside>

        <main className="flex-1 p-6">
          {active === "Dashboard" && (
            <>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div className="bg-white border rounded-lg p-4">
                  <p className="text-sm text-gray-600">Missed Pickups</p>
                  <p className="text-2xl font-semibold">3</p>
                </div>

                <div className="bg-white border rounded-lg p-4">
                  <p className="text-sm text-gray-600">Resolved</p>
                  <p className="text-2xl font-semibold">7</p>
                </div>

                <div className="bg-white border rounded-lg p-4">
                  <p className="text-sm text-gray-600">Open Issues</p>
                  <p className="text-2xl font-semibold">2</p>
                </div>
              </div>

              <div className="mt-6 bg-white border rounded-lg p-4">
                <h2 className="text-md font-semibold mb-3">Recent Activity</h2>
                <p className="text-sm text-gray-700">
                  Dashboard layout created and ready for future features.
                </p>
              </div>
            </>
          )}

          {active !== "Dashboard" && (
            <div className="bg-white border rounded-lg p-6">
              <h2 className="text-lg font-semibold mb-2">{active}</h2>
              <p className="text-sm text-gray-600">
                Placeholder page. We’ll build this feature next.
              </p>
            </div>
          )}
        </main>
      </div>
    </div>
  );
}
