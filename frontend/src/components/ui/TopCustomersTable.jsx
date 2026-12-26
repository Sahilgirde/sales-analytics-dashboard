// src/components/ui/TopCustomersTable.jsx
// -----------------------------------------
// Renders a ranked table of top customers by revenue.

import React from "react";

export default function TopCustomersTable({ data }) {
  const customers = data?.top_customers || [];

  return (
    <div className="bg-[#1a1a1a] p-3 flex-1 overflow-auto">
      <h3 className="text-xs font-semibold text-[#ccc] mb-2 border-b border-[#333] pb-1 uppercase tracking-wider">
        Sample List (Top Customers)
      </h3>

      {customers.length === 0 || (customers.length === 1 && customers[0].customer_name === "Guest") ? (
        <div className="text-[#666] text-xs py-4 text-center">
          No customer identity data available.
        </div>
      ) : (
        <div className="overflow-x-auto">
          <table className="w-full text-[10px] leading-tight">
            <tbody>
              {customers.map((c, i) => (
                <tr key={c.customer_name} className="border-b border-[#222]">
                  <td className="py-2">
                    <div className="text-[#888] mb-1">• ID: {i + 1}</div>
                    <div className="text-[#ccc] font-medium mb-1">Customer: {c.customer_name}</div>
                    <div className="grid grid-cols-2 gap-1 text-[#aaa]">
                      <div>Rev: <span className="text-[#ddd]">₹{(c.total_revenue / 1000).toFixed(1)}k</span></div>
                      <div>Ord: <span className="text-[#ddd]">{c.orders}</span></div>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
