// src/pages/UploadPage.jsx
// -------------------------
// CSV dataset upload page with drag-and-drop support and recent datasets list.

import React, { useState, useRef, useCallback } from "react";
import { uploadDataset, fetchDatasets } from "../services/api";

export default function UploadPage({ onDatasetReady }) {
  const [dragOver, setDragOver] = useState(false);
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState(null);
  const [recentDatasets, setRecentDatasets] = useState([]);
  const [loadingRecent, setLoadingRecent] = useState(false);
  const fileRef = useRef(null);

  // Load recent datasets on mount
  React.useEffect(() => {
    (async () => {
      setLoadingRecent(true);
      try {
        const res = await fetchDatasets();
        setRecentDatasets(res.data || []);
      } catch {
        // Non-critical; silently ignore
      } finally {
        setLoadingRecent(false);
      }
    })();
  }, []);

  // ── File handling ──────────────────────────────────────────────────────────
  const handleFile = useCallback(
    async (file) => {
      if (!file) return;
      if (!file.name.endsWith(".csv")) {
        setError("Only CSV files are supported.");
        return;
      }

      setError(null);
      setUploading(true);

      try {
        const result = await uploadDataset(file);
        onDatasetReady(result.dataset_id, result.meta);
      } catch (err) {
        setError(err.message || "Upload failed. Please try again.");
      } finally {
        setUploading(false);
      }
    },
    [onDatasetReady]
  );

  const onDrop = useCallback(
    (e) => {
      e.preventDefault();
      setDragOver(false);
      const file = e.dataTransfer.files[0];
      handleFile(file);
    },
    [handleFile]
  );

  return (
    <div className="min-h-screen bg-slate-900 flex flex-col font-sans relative overflow-hidden">
      
      {/* ── Background Animations ── */}
      <div className="absolute top-[-15%] right-[-5%] w-[500px] h-[500px] bg-indigo-600 rounded-full mix-blend-multiply filter blur-[150px] opacity-40 animate-blob"></div>
      <div className="absolute bottom-[-10%] left-[-10%] w-[500px] h-[500px] bg-blue-600 rounded-full mix-blend-multiply filter blur-[150px] opacity-40 animate-blob animation-delay-4000"></div>

      {/* ── Header ──────────────────────────────────────────────────────────── */}
      <header className="relative z-10 bg-white/5 backdrop-blur-xl border-b border-white/10 px-8 py-5 flex items-center gap-4">
        <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-blue-400 via-indigo-500 to-purple-500 flex items-center justify-center text-white font-bold text-xl shadow-[0_0_15px_rgba(99,102,241,0.5)] transform hover:scale-110 transition-all duration-300">
          S
        </div>
        <div>
          <h1 className="text-lg font-bold text-white tracking-wide">Sales Analytics Intelligence</h1>
          <p className="text-xs text-indigo-200/70 font-medium tracking-wider uppercase">Data Ingestion Portal</p>
        </div>
      </header>

      {/* ── Main Content ─────────────────────────────────────────────────────── */}
      <main className="relative z-10 flex-1 flex items-center justify-center px-4 py-12">
        <div className="w-full max-w-2xl space-y-8 animate-fade-in">
          
          {/* Hero text */}
          <div className="text-center mb-10">
            <h2 className="text-4xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-purple-400 mb-3 drop-shadow-sm">
              Upload Your Sales Data
            </h2>
            <p className="text-indigo-200/80 text-lg">
              Drop a CSV file and get instant ML-driven analytics — revenue forecasting, market basket analysis, and regional breakdowns.
            </p>
          </div>

          {/* Drop zone */}
          <div
            onDragOver={(e) => { e.preventDefault(); setDragOver(true); }}
            onDragLeave={() => setDragOver(false)}
            onDrop={onDrop}
            onClick={() => fileRef.current?.click()}
            className={`
              cursor-pointer border-2 border-dashed rounded-[2rem] p-16 text-center transition-all duration-300 backdrop-blur-md relative overflow-hidden group
              ${dragOver
                ? "border-indigo-400 bg-indigo-500/20 scale-[1.02] shadow-[0_0_30px_rgba(99,102,241,0.3)]"
                : "border-white/20 bg-white/5 hover:border-indigo-400/60 hover:bg-white/10 hover:shadow-[0_0_40px_rgba(99,102,241,0.15)]"
              }
              ${uploading ? "opacity-50 pointer-events-none" : ""}
            `}
          >
            {/* Glow effect on hover */}
            <div className="absolute inset-0 bg-gradient-to-r from-blue-500/0 via-indigo-500/10 to-purple-500/0 opacity-0 group-hover:opacity-100 transition-opacity duration-700 pointer-events-none"></div>

            <input
              ref={fileRef}
              type="file"
              accept=".csv"
              className="hidden"
              onChange={(e) => handleFile(e.target.files[0])}
            />

            {uploading ? (
              <div className="flex flex-col items-center gap-4 relative z-10">
                <div className="w-16 h-16 border-4 border-indigo-500/30 border-t-indigo-400 rounded-full animate-spin shadow-[0_0_15px_rgba(99,102,241,0.5)]" />
                <p className="text-lg font-bold text-indigo-300 animate-pulse">Running ML Pipelines...</p>
              </div>
            ) : (
              <div className="relative z-10 flex flex-col items-center">
                <div className="text-6xl mb-6 transform group-hover:-translate-y-2 transition-transform duration-300 animate-float">📊</div>
                <p className="text-xl font-bold text-white mb-2">
                  Drag & Drop your CSV here
                </p>
                <button className="px-6 py-2 mt-2 bg-white/10 hover:bg-white/20 text-white border border-white/10 rounded-full font-medium transition-colors duration-300 shadow-sm backdrop-blur-sm">
                  Browse Files
                </button>
                <p className="text-xs text-indigo-300/60 mt-6 max-w-md mx-auto leading-relaxed">
                  Supported formats: .CSV
                </p>
              </div>
            )}
          </div>

          {/* Error message */}
          {error && (
            <div className="bg-red-500/10 border border-red-500/30 text-red-400 rounded-2xl px-5 py-4 text-sm flex items-center gap-3 shadow-lg backdrop-blur-md animate-fade-in">
              <span className="text-xl">⚠️</span>
              <span className="font-medium">{error}</span>
            </div>
          )}

          {/* Sample dataset hint */}
          <div className="bg-white/5 border border-white/10 rounded-2xl px-6 py-5 text-sm text-indigo-200/80 flex items-start gap-4 shadow-lg backdrop-blur-md hover:bg-white/10 transition-colors duration-300">
            <div className="text-3xl animate-pulse">💡</div>
            <div>
              <p className="font-bold text-white text-base mb-1">Testing the platform?</p>
              <p className="leading-relaxed">
                Use the {" "}
                <code className="bg-indigo-500/20 text-indigo-300 border border-indigo-500/30 px-2 py-1 rounded-md text-xs font-mono shadow-sm">
                  dataset/amazon_india_electronics.csv
                </code>{" "}
                file included in this repository to explore the full dashboard with rich ML insights.
              </p>
            </div>
          </div>

          {/* Recent datasets */}
          {recentDatasets.length > 0 && (
            <div className="bg-white/5 border border-white/10 rounded-2xl p-6 shadow-lg backdrop-blur-md">
              <h3 className="text-sm font-bold text-white mb-4 uppercase tracking-wider">Recent Ingestions</h3>
              <div className="space-y-3">
                {recentDatasets.slice(0, 5).map((ds) => (
                  <button
                    key={ds.dataset_id}
                    onClick={() => onDatasetReady(ds.dataset_id, ds)}
                    className="w-full flex items-center justify-between px-5 py-3.5 rounded-xl bg-white/5 border border-white/5 hover:bg-indigo-500/20 hover:border-indigo-500/30 transition-all duration-300 text-left group"
                  >
                    <div>
                      <p className="text-sm font-bold text-white group-hover:text-indigo-300 transition-colors">
                        {ds.filename}
                      </p>
                      <p className="text-xs text-indigo-200/50 mt-0.5">
                        {ds.rows?.toLocaleString('en-IN') || 0} rows · {ds.size_kb?.toLocaleString('en-IN') || 0} KB
                      </p>
                    </div>
                    <div className="w-8 h-8 rounded-full bg-white/5 flex items-center justify-center group-hover:bg-indigo-500/40 transition-colors">
                      <span className="text-indigo-400 group-hover:text-white transform group-hover:translate-x-1 transition-all">
                        →
                      </span>
                    </div>
                  </button>
                ))}
              </div>
            </div>
          )}
        </div>
      </main>
    </div>
  );
}
