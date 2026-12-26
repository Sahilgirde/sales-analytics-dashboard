// src/components/ui/KPICards.jsx
// --------------------------------
// Summary metric cards shown at the top of the dashboard.

import React from "react";

const fmt = {
  currency: (v) =>
    new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR", maximumFractionDigits: 0 }).format(v),
  number: (v) => new Intl.NumberFormat("en-US").format(v),
  percent: (v) => `${v >= 0 ? "+" : ""}${v?.toFixed(1)}%`,
};

const cards = [
  {
    key: "total_revenue",
    label: "Total Revenue",
    format: "currency",
  },
  {
    key: "total_profit",
    label: "Total Profit",
    format: "currency",
  },
  {
    key: "total_orders",
    label: "Total Orders",
    format: "number",
  },
  {
    key: "total_customers",
    label: "Customers",
    format: "number",
  },
];

function KPICard({ config, value }) {
  const displayValue =
    value != null
      ? config.format === "currency"
        ? fmt.currency(value)
        : config.format === "percent"
        ? `${value?.toFixed(1)}%`
        : fmt.number(value)
      : "—";

  return (
    <div className="bg-[#1a1a1a] p-4 flex flex-col justify-center items-center text-center h-full border-t-[3px] border-[#a16207]">
      {/* Value */}
      <div className={`text-3xl text-[#eee] tracking-tight mb-1`}>{displayValue}</div>
      {/* Label */}
      <div className="text-xs font-normal text-[#888]">{config.label}</div>
    </div>
  );
}

export default function KPICards({ kpi }) {
  if (!kpi) {
    return (
      <div className="grid grid-cols-2 gap-1 h-24">
        {cards.map((c) => (
          <div key={c.key} className="bg-[#1a1a1a] animate-pulse h-full" />
        ))}
      </div>
    );
  }

  return (
    <div className="grid grid-cols-2 gap-1">
      {cards.map((c) => (
        <KPICard
          key={c.key}
          config={c}
          value={kpi[c.key]}
        />
      ))}
    </div>
  );
}
