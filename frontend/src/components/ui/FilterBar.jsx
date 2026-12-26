// src/components/ui/FilterBar.jsx
// --------------------------------
// Dashboard filter controls: Region, Category, Date range, and Clear button.

import React from "react";

export default function FilterBar({ filterOptions, filters, onFilterChange, onClear, onDownload, loading }) {
  const regions = filterOptions?.regions || [];
  const categories = filterOptions?.categories || [];
  const dateRange = filterOptions?.date_range || {};

  return (
    <div className="flex items-center gap-4 text-xs font-sans">
      
      {/* Region selector */}
      <div className="flex items-center gap-1.5">
        <label className="text-gray-400 font-medium">Region:</label>
        <select
          value={filters.region || ""}
          onChange={(e) => onFilterChange("region", e.target.value)}
          className="bg-[#222] border border-[#444] text-[#ccc] rounded-sm px-2 py-0.5 focus:outline-none focus:border-[#666] transition-colors"
        >
          <option value="">None</option>
          {regions.map((r) => (
            <option key={r} value={r}>{r}</option>
          ))}
        </select>
      </div>

      {/* Category selector */}
      <div className="flex items-center gap-1.5">
        <label className="text-gray-400 font-medium">Category:</label>
        <select
          value={filters.category || ""}
          onChange={(e) => onFilterChange("category", e.target.value)}
          className="bg-[#222] border border-[#444] text-[#ccc] rounded-sm px-2 py-0.5 focus:outline-none focus:border-[#666] transition-colors"
        >
          <option value="">None</option>
          {categories.map((c) => (
            <option key={c} value={c}>{c}</option>
          ))}
        </select>
      </div>

      {/* Start date */}
      <div className="flex items-center gap-1.5">
        <label className="text-gray-400 font-medium">From:</label>
        <input
          type="date"
          value={filters.start_date || ""}
          min={dateRange.min}
          max={dateRange.max}
          onChange={(e) => onFilterChange("start_date", e.target.value)}
          className="bg-[#222] border border-[#444] text-[#ccc] rounded-sm px-2 py-0.5 focus:outline-none focus:border-[#666] transition-colors [color-scheme:dark]"
        />
      </div>

      {/* End date */}
      <div className="flex items-center gap-1.5">
        <label className="text-gray-400 font-medium">To:</label>
        <input
          type="date"
          value={filters.end_date || ""}
          min={dateRange.min}
          max={dateRange.max}
          onChange={(e) => onFilterChange("end_date", e.target.value)}
          className="bg-[#222] border border-[#444] text-[#ccc] rounded-sm px-2 py-0.5 focus:outline-none focus:border-[#666] transition-colors [color-scheme:dark]"
        />
      </div>

      {/* Clear filters */}
      <button
        onClick={onClear}
        className="text-gray-400 hover:text-white px-2 py-0.5"
        title="Clear Filters"
      >
        ✕
      </button>

      {/* Download button */}
      <button
        onClick={onDownload}
        disabled={loading}
        className="ml-2 bg-[#222] border border-[#444] hover:bg-[#333] text-gray-300 px-3 py-1 rounded-sm transition-colors disabled:opacity-50"
      >
        Export Report
      </button>
    </div>
  );
}
