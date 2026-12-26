// src/App.js
// ----------
// Root application component.
// Manages authentication and navigation between UploadPage and DashboardPage.

import React, { useState, useEffect } from "react";
import AuthPage from "./pages/AuthPage";
import UploadPage from "./pages/UploadPage";
import DashboardPage from "./pages/DashboardPage";

export default function App() {
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [activeDataset, setActiveDataset] = useState(null);

  useEffect(() => {
    const token = localStorage.getItem("token");
    if (token) setIsAuthenticated(true);
  }, []);

  const handleLogout = () => {
    localStorage.removeItem("token");
    setIsAuthenticated(false);
    setActiveDataset(null);
  };

  if (!isAuthenticated) {
    return <AuthPage onLogin={() => setIsAuthenticated(true)} />;
  }

  if (!activeDataset) {
    return (
      <div className="min-h-screen bg-gray-100 flex flex-col">
        <div className="p-4 bg-white shadow flex justify-between items-center">
          <h1 className="text-xl font-bold text-gray-800">Sales Dashboard</h1>
          <button onClick={handleLogout} className="text-sm text-gray-500 hover:text-gray-700">Logout</button>
        </div>
        <UploadPage onDatasetReady={(id, meta) => setActiveDataset({ id, meta })} />
      </div>
    );
  }

  return (
    <DashboardPage
      datasetId={activeDataset.id}
      meta={activeDataset.meta}
      onBack={() => setActiveDataset(null)}
      onLogout={handleLogout}
    />
  );
}
