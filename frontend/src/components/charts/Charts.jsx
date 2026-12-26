// src/components/charts/Charts.jsx
// ----------------------------------
// Reusable Chart.js wrappers for the dashboard.
// Each component accepts processed data and renders the appropriate chart.

import React from "react";
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  LineElement,
  PointElement,
  ArcElement,
  Title,
  Tooltip,
  Legend,
  Filler,
} from "chart.js";
import { Bar, Line, Doughnut, Pie } from "react-chartjs-2";

// Register all Chart.js components
ChartJS.register(
  CategoryScale, LinearScale, BarElement, LineElement,
  PointElement, ArcElement, Title, Tooltip, Legend, Filler
);

// ── Shared palette ────────────────────────────────────────────────────────────
const PALETTE = [
  "#a855f7", "#ef4444", "#eab308", "#06b6d4",
  "#3b82f6", "#10b981", "#f97316", "#ec4899",
];

const chartCard = "bg-[#1a1a1a] p-3 w-full h-full flex flex-col";

// ── Shared options ─────────────────────────────────────────────────────────────
const baseOptions = {
  responsive: true,
  maintainAspectRatio: false,
  color: "#ccc",
  plugins: {
    legend: { 
      position: "bottom", 
      labels: { boxWidth: 8, font: { size: 9 }, color: "#aaa" } 
    },
    tooltip: { 
      mode: "index", 
      intersect: false,
      backgroundColor: "rgba(0,0,0,0.8)",
      titleColor: "#fff",
      bodyColor: "#ccc",
      borderColor: "#333",
      borderWidth: 1,
      padding: 6,
      bodyFont: { size: 10 },
      titleFont: { size: 11 }
    },
  },
};

const gridOptions = {
  color: "#333",
  drawBorder: false,
};

const tickOptions = {
  color: "#888",
  font: { size: 9 }
};

const Header = ({ title, tooltip }) => (
  <h3 className="text-xs font-semibold text-[#ccc] mb-2 border-b border-[#333] pb-1 text-center relative group">
    {title}
    {tooltip && (
      <span className="ml-1 cursor-help text-[#666] hover:text-[#aaa] inline-block border border-[#444] rounded-full w-3.5 h-3.5 leading-none text-center text-[10px]" title={tooltip}>
        ?
      </span>
    )}
  </h3>
);

// ── Top Products Bar Chart ────────────────────────────────────────────────────
export function TopProductsChart({ data }) {
  if (!data?.length) return <ChartSkeleton />;

  const top8 = data.slice(0, 6);
  const chartData = {
    labels: top8.map((p) => p.product_name),
    datasets: [
      {
        label: "Revenue (₹)",
        data: top8.map((p) => p.total_revenue),
        backgroundColor: "#a855f7", // purple
      },
    ],
  };

  const options = {
    ...baseOptions,
    indexAxis: "y",
    plugins: {
      ...baseOptions.plugins,
      legend: { display: false },
    },
    scales: {
      x: {
        grid: gridOptions,
        ticks: { ...tickOptions, callback: (v) => `${(v / 1000).toFixed(0)}k` },
      },
      y: { grid: { display: false }, ticks: tickOptions },
    },
  };

  return (
    <div className={chartCard}>
      <Header title="Top Products (Revenue)" tooltip="Best-selling products sorted by total revenue." />
      <div className="flex-1 relative min-h-[150px]">
        <Bar data={chartData} options={options} />
      </div>
    </div>
  );
}

// ── Monthly Sales Line Chart ──────────────────────────────────────────────────
export function MonthlySalesChart({ data }) {
  if (!data?.length) return <ChartSkeleton />;

  const chartData = {
    labels: data.map((d) => d.month_label),
    datasets: [
      {
        label: "Revenue",
        data: data.map((d) => d.revenue),
        borderColor: "#d97706", // amber/orange
        backgroundColor: "transparent",
        tension: 0,
        fill: false,
        pointRadius: 2,
        pointBackgroundColor: "#d97706",
        borderWidth: 1.5,
      },
    ],
  };

  const options = {
    ...baseOptions,
    plugins: {
      ...baseOptions.plugins,
      legend: { display: false }
    },
    scales: {
      x: { grid: { display: false }, ticks: tickOptions },
      y: {
        grid: gridOptions,
        ticks: { ...tickOptions, callback: (v) => `${(v / 1000).toFixed(0)}k` },
      },
    },
  };

  return (
    <div className={chartCard}>
      <Header title="Revenue by Month" tooltip="Macro monthly view of gross revenue." />
      <div className="flex-1 relative min-h-[150px]">
        <Line data={chartData} options={options} />
      </div>
    </div>
  );
}

// ── Region Sales Doughnut Chart ───────────────────────────────────────────────
export function RegionSalesChart({ data }) {
  if (!data?.length) return <ChartSkeleton />;

  const chartData = {
    labels: data.map((r) => r.region),
    datasets: [
      {
        data: data.map((r) => r.total_revenue),
        backgroundColor: PALETTE,
        borderWidth: 1,
        borderColor: "#1a1a1a",
      },
    ],
  };

  const options = {
    ...baseOptions,
    cutout: "0%", // Make it a pie chart like in the reference if possible, or keep doughnut
    plugins: {
      ...baseOptions.plugins,
      legend: { position: "right", labels: { boxWidth: 8, font: { size: 9 }, color: "#aaa" } }
    },
  };

  return (
    <div className={chartCard}>
      <Header title="Region Breakdown" tooltip="Percentage of total revenue per region." />
      <div className="flex-1 relative min-h-[150px]">
        <Pie data={chartData} options={options} />
      </div>
    </div>
  );
}

// ── Category Breakdown Bar Chart ──────────────────────────────────────────────
export function CategoryChart({ data }) {
  if (!data?.length) return <ChartSkeleton />;

  const chartData = {
    labels: data.map((c) => c.category),
    datasets: [
      {
        label: "Revenue",
        data: data.map((c) => c.total_revenue),
        backgroundColor: "#b45309", // brown
      },
    ],
  };

  const options = {
    ...baseOptions,
    indexAxis: "y",
    plugins: {
      ...baseOptions.plugins,
      legend: { display: false },
    },
    scales: {
      x: { grid: gridOptions, ticks: { ...tickOptions, callback: (v) => `${(v / 1000).toFixed(0)}k` } },
      y: { grid: { display: false }, ticks: tickOptions },
    },
  };

  return (
    <div className={chartCard}>
      <Header title="Category Revenue" tooltip="Total revenue generated per product category." />
      <div className="flex-1 relative min-h-[150px]">
        <Bar data={chartData} options={options} />
      </div>
    </div>
  );
}

// ── Customer Segment Pie Chart ────────────────────────────────────────────────
export function CustomerSegmentChart({ data }) {
  const segments = data?.segments;
  if (!segments?.length) return <ChartSkeleton />;

  const chartData = {
    labels: segments.map((s) => s.segment),
    datasets: [
      {
        data: segments.map((s) => s.total_revenue),
        backgroundColor: ["#0ea5e9", "#eab308", "#a855f7"],
        borderWidth: 1,
        borderColor: "#1a1a1a",
      },
    ],
  };

  const options = {
    ...baseOptions,
    plugins: {
      ...baseOptions.plugins,
      legend: { position: "right", labels: { boxWidth: 8, font: { size: 9 }, color: "#aaa" } }
    },
  };

  return (
    <div className={chartCard}>
      <Header title="Segment Mix" tooltip="Customer value segmentation using K-Means clustering." />
      <div className="flex-1 relative min-h-[150px]">
        <Pie data={chartData} options={options} />
      </div>
    </div>
  );
}

// ── Growth Trend Chart ────────────────────────────────────────────────────────
export function GrowthTrendChart({ data }) {
  const quarterly = data?.quarterly;
  if (!quarterly?.length) return <ChartSkeleton />;

  const chartData = {
    labels: quarterly.map((q) => q.quarter),
    datasets: [
      {
        label: "Revenue",
        data: quarterly.map((q) => q.revenue),
        backgroundColor: "#dc2626", // red
      },
    ],
  };

  const options = {
    ...baseOptions,
    indexAxis: "y",
    plugins: {
      ...baseOptions.plugins,
      legend: { display: false },
    },
    scales: {
      x: { grid: gridOptions, ticks: { ...tickOptions, callback: (v) => `${(v / 1000).toFixed(0)}k` } },
      y: { grid: { display: false }, ticks: tickOptions },
    },
  };

  return (
    <div className={chartCard}>
      <Header title="Quarterly Growth" tooltip="Quarter-over-Quarter gross revenue." />
      <div className="flex-1 relative min-h-[150px]">
        <Bar data={chartData} options={options} />
      </div>
    </div>
  );
}

// ── Skeleton placeholder ──────────────────────────────────────────────────────
function ChartSkeleton() {
  return (
    <div className={`${chartCard} animate-pulse`}>
      <div className="h-3 w-1/3 bg-[#333] mb-2 mx-auto" />
      <div className="flex-1 bg-[#222]" />
    </div>
  );
}

// ── ML Forecast Line Chart (Used as Map Substitute) ──────────────────────────
export function ForecastChart({ data }) {
  if (!data?.length) return <ChartSkeleton />;

  const chartData = {
    labels: data.map((d) => d.month),
    datasets: [
      {
        label: "Actual & Forecast",
        data: data.map((d) => d.predicted_revenue),
        borderColor: "#a855f7",
        backgroundColor: "transparent",
        borderWidth: 1,
        tension: 0,
        pointRadius: 2,
        pointBackgroundColor: "#a855f7"
      },
    ],
  };

  const options = {
    ...baseOptions,
    plugins: {
      ...baseOptions.plugins,
      legend: { display: false }
    },
    scales: {
      x: { grid: { display: false }, ticks: tickOptions },
      y: {
        grid: gridOptions,
        ticks: { ...tickOptions, callback: (v) => `${(v / 1000).toFixed(0)}k` },
      },
    },
  };

  return (
    <div className={chartCard}>
      <h3 className="text-sm font-semibold text-[#ccc] mb-2 border-b border-[#333] pb-1 flex justify-between">
        <span>Map / Forecast Overview</span>
        <span className="text-xs text-[#888] font-normal">Zoom in</span>
      </h3>
      <div className="flex-1 relative min-h-[300px]">
        {/* Placeholder for map area from image */}
        <div className="absolute inset-0 flex items-center justify-center pointer-events-none opacity-20">
          <span className="text-6xl">🗺️</span>
        </div>
        <Line data={chartData} options={options} />
      </div>
    </div>
  );
}


// ── Daily Sales Area Chart ──────────────────────────────────────────────────
export function DailySalesChart({ data }) {
  if (!data?.length) return <ChartSkeleton />;

  const chartData = {
    labels: data.map((d) => d.date),
    datasets: [
      {
        label: "Daily Revenue",
        data: data.map((d) => d.revenue),
        borderColor: "#10b981", // emerald
        backgroundColor: "rgba(16, 185, 129, 0.1)",
        tension: 0.2,
        fill: true,
        pointRadius: 0, // hide points for density
        borderWidth: 1.5,
      },
    ],
  };

  const options = {
    ...baseOptions,
    plugins: {
      ...baseOptions.plugins,
      legend: { display: false }
    },
    scales: {
      x: { grid: { display: false }, ticks: { ...tickOptions, maxTicksLimit: 10 } },
      y: {
        grid: gridOptions,
        ticks: { ...tickOptions, callback: (v) => `${(v / 1000).toFixed(0)}k` },
      },
    },
  };

  return (
    <div className={chartCard}>
      <Header title="Daily Revenue Trend" tooltip="High-resolution view of daily revenue spikes and dips." />
      <div className="flex-1 relative min-h-[150px]">
        <Line data={chartData} options={options} />
      </div>
    </div>
  );
}

// ── Day of Week Bar Chart ─────────────────────────────────────────────────────
export function DayOfWeekChart({ data }) {
  if (!data?.length) return <ChartSkeleton />;

  const chartData = {
    labels: data.map((d) => d.day.substring(0, 3)),
    datasets: [
      {
        label: "Revenue",
        data: data.map((d) => d.revenue),
        backgroundColor: "#06b6d4", // cyan
      },
    ],
  };

  const options = {
    ...baseOptions,
    plugins: {
      ...baseOptions.plugins,
      legend: { display: false },
    },
    scales: {
      x: { grid: { display: false }, ticks: tickOptions },
      y: { grid: gridOptions, ticks: { ...tickOptions, callback: (v) => `${(v / 1000).toFixed(0)}k` } },
    },
  };

  return (
    <div className={chartCard}>
      <Header title="Sales by Day of Week" tooltip="Identifies the most profitable days for targeted marketing." />
      <div className="flex-1 relative min-h-[150px]">
        <Bar data={chartData} options={options} />
      </div>
    </div>
  );
}

