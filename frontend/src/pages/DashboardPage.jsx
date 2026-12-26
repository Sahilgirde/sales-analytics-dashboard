// src/pages/DashboardPage.jsx
// ----------------------------
// Main analytics dashboard. Renders KPI cards, all charts, and filter controls.

import React from "react";
import { useDashboard } from "../hooks/useDashboard";
import { downloadReport } from "../services/api";
import KPICards from "../components/ui/KPICards";
import FilterBar from "../components/ui/FilterBar";
import TopCustomersTable from "../components/ui/TopCustomersTable";
import ChatWidget from "../components/ui/ChatWidget";
import { SkeletonCard, SkeletonChart, SkeletonTable } from "../components/ui/Skeleton";
import {
  TopProductsChart,
  MonthlySalesChart,
  RegionSalesChart,
  CategoryChart,
  CustomerSegmentChart,
  GrowthTrendChart,
  ForecastChart,
  DailySalesChart,
  DayOfWeekChart,
} from "../components/charts/Charts";
import {
  AnomaliesList,
  CustomerClustersList,
  RecommendationsList,
} from "../components/charts/MLInsights";

export default function DashboardPage({ datasetId, meta, onBack, onLogout }) {
  const { data, loading, error, filters, updateFilter, clearFilters, refetch } =
    useDashboard(datasetId);

  const handleDownload = async () => {
    try {
      await downloadReport(datasetId, filters);
    } catch (err) {
      alert("Report download failed: " + err.message);
    }
  };

  const isInitialLoad = loading && !data.kpi;

  return (
    <div className="min-h-screen bg-[#000000] text-gray-300 font-sans flex flex-col">
      {/* ── Chat Widget ──────────────────────────────────────────────────────── */}
      <ChatWidget datasetId={datasetId} />

      {/* ── Top Navigation / Filter Bar (Combined for density) ─────────────── */}
      <header className="bg-[#121212] border-b border-[#333] sticky top-0 z-40 px-3 py-2 flex items-center justify-between shrink-0 h-12">
        <div className="flex items-center gap-4">
          <div className="text-white font-bold text-lg leading-none border-r border-[#333] pr-4 py-1">
            Sales Platform <span className="text-[#888] text-xs font-normal align-top">BETA</span>
          </div>
          <FilterBar
            filterOptions={data.filterOptions}
            filters={filters}
            onFilterChange={updateFilter}
            onClear={clearFilters}
            onDownload={handleDownload}
            loading={loading}
          />
        </div>
        
        <div className="flex items-center gap-3">
          {loading && !isInitialLoad && (
            <span className="text-xs text-yellow-500 animate-pulse">Refreshing...</span>
          )}
          {meta && (
            <span className="text-xs text-gray-500">
              {meta.filename} ({meta.rows?.toLocaleString('en-IN')} rows)
            </span>
          )}
          <button onClick={onBack} className="text-xs bg-[#222] hover:bg-[#333] text-gray-300 px-3 py-1 rounded-sm border border-[#444] transition-colors">
            Upload
          </button>
          <button onClick={onLogout} className="text-xs bg-[#222] hover:bg-red-900/50 text-gray-300 px-3 py-1 rounded-sm border border-[#444] hover:border-red-500 transition-colors">
            Logout
          </button>
        </div>
      </header>

      {/* ── Main Content Grid ────────────────────────────────────────────────── */}
      <main className="p-1 flex-1 flex flex-col relative z-10 overflow-hidden">
        {error && (
          <div className="bg-red-900/50 border border-red-500 text-red-200 px-3 py-2 text-sm flex items-center gap-2 mb-1 shrink-0">
            ⚠️ {error}
          </div>
        )}

        {isInitialLoad ? (
          <div className="grid grid-cols-12 gap-1 flex-1">
            <div className="col-span-2 space-y-1"><SkeletonTable /></div>
            <div className="col-span-7 space-y-1"><SkeletonChart height="h-[400px]" /></div>
            <div className="col-span-3 space-y-1"><SkeletonCard /></div>
          </div>
        ) : (
          <div className="grid grid-cols-12 gap-1 flex-1 overflow-auto custom-scrollbar">
            
            {/* LEFT COLUMN: ML Insights & Tables (Simulating "Sample List") */}
            <div className="col-span-12 lg:col-span-3 xl:col-span-2 flex flex-col gap-1">
              <div className="h-[250px] flex flex-col"><TopCustomersTable data={data.customerInsights} /></div>
              <div className="h-[200px] flex flex-col"><AnomaliesList data={data.anomalies} /></div>
              <div className="h-[200px] flex flex-col"><RecommendationsList data={data.recommendations} /></div>
              <div className="flex-1 flex flex-col min-h-[200px]"><CustomerClustersList data={data.customerSegments} /></div>
            </div>

            {/* MIDDLE COLUMN: Large Charts */}
            <div className="col-span-12 lg:col-span-6 xl:col-span-7 flex flex-col gap-1">
              {/* Main Map/Chart Area */}
              <div className="bg-[#1a1a1a] h-[450px]">
                <ForecastChart data={data.forecast} />
              </div>
              
              {/* Middle Bottom Row */}
              <div className="grid grid-cols-2 gap-1 h-[250px]">
                <DailySalesChart data={data.dailySales} />
                <DayOfWeekChart data={data.dayOfWeek} />
              </div>
              
              <div className="grid grid-cols-2 gap-1 h-[250px]">
                <CategoryChart data={data.categoryBreakdown} />
                <TopProductsChart data={data.topProducts} />
              </div>
              
              <div className="grid grid-cols-2 gap-1 flex-1 min-h-[250px]">
                <GrowthTrendChart data={data.growthTrends} />
                <MonthlySalesChart data={data.monthlySales} />
              </div>
            </div>

            {/* RIGHT COLUMN: KPIs & Donut Charts */}
            <div className="col-span-12 lg:col-span-3 xl:col-span-3 flex flex-col gap-1">
              <div className="shrink-0">{data.kpi && <KPICards kpi={data.kpi} />}</div>
              <div className="h-[250px]"><RegionSalesChart data={data.regionSales} /></div>
              <div className="h-[250px]"><CustomerSegmentChart data={data.customerSegments} /></div>
              
              {data.regionSales?.length > 0 && (
                <div className="bg-[#1a1a1a] p-3 flex-1 flex flex-col min-h-[150px]">
                  <h3 className="text-xs font-semibold text-[#ccc] mb-2 border-b border-[#333] pb-1 uppercase tracking-wider shrink-0">Region Table</h3>
                  <div className="flex-1 overflow-auto custom-scrollbar">
                    <table className="w-full text-xs">
                      <thead className="sticky top-0 bg-[#1a1a1a]">
                        <tr className="text-[#888]">
                          <th className="text-left font-normal pb-1 border-b border-[#333]">Region</th>
                          <th className="text-right font-normal pb-1 border-b border-[#333]">Revenue</th>
                        </tr>
                      </thead>
                      <tbody>
                        {data.regionSales.map(r => (
                          <tr key={r.region} className="border-b border-[#222]">
                            <td className="py-1.5 text-[#ccc]">{r.region}</td>
                            <td className="py-1.5 text-right text-[#eab308]">₹{r.total_revenue.toLocaleString('en-IN')}</td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                </div>
              )}
            </div>

            {/* RAW DATA TABLE AT BOTTOM (Full width) */}
            {data.rawData?.data?.length > 0 && (
              <div className="col-span-12 bg-[#1a1a1a] p-3 overflow-hidden mt-1 flex flex-col h-[300px]">
                <h3 className="text-xs font-semibold text-[#ccc] mb-2 border-b border-[#333] pb-1 uppercase tracking-wider shrink-0">
                  Raw Data (Page {data.rawData.page})
                </h3>
                <div className="overflow-x-auto overflow-y-auto flex-1 custom-scrollbar">
                  <table className="w-full text-xs whitespace-nowrap">
                    <thead className="sticky top-0 bg-[#222] z-10 shadow-sm">
                      <tr>
                        {Object.keys(data.rawData.data[0]).map((key) => (
                          <th key={key} className="text-left py-1.5 px-3 text-[#888] font-normal border-b border-[#444]">
                            {key}
                          </th>
                        ))}
                      </tr>
                    </thead>
                    <tbody>
                      {data.rawData.data.map((row, i) => (
                        <tr key={i} className="hover:bg-[#2a2a2a] border-b border-[#222]">
                          {Object.values(row).map((val, j) => (
                            <td key={j} className="py-1 px-3 text-[#aaa]">
                              {typeof val === 'number' && val > 1000 ? `₹${val.toLocaleString('en-IN')}` : String(val)}
                            </td>
                          ))}
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            )}
            
          </div>
        )}
      </main>
    </div>
  );
}
