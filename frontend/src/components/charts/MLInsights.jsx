import React from "react";

export function AnomaliesList({ data }) {
  if (!data?.length) return (
    <div className="bg-[#1a1a1a] p-3 flex-1">
      <h3 className="text-xs font-semibold text-[#ccc] mb-2 border-b border-[#333] pb-1 uppercase tracking-wider">
        Anomalies
      </h3>
      <div className="text-[#666] text-xs py-4 text-center">No anomalies found.</div>
    </div>
  );

  return (
    <div className="bg-[#1a1a1a] p-3 flex-1 overflow-auto">
      <h3 className="text-xs font-semibold text-[#ccc] mb-2 border-b border-[#333] pb-1 uppercase tracking-wider">
        Anomalies (Z-Score &gt; 2.0)
      </h3>
      <div className="overflow-x-auto">
        <table className="w-full text-[10px] leading-tight">
          <tbody>
            {data.map((a, i) => (
              <tr key={i} className="border-b border-[#222]">
                <td className="py-2">
                  <div className="text-[#888] mb-1">• {a.date}</div>
                  <div className="grid grid-cols-2 gap-x-1 gap-y-0.5 text-[#aaa]">
                    <div>Type: <span className={a.type === 'Spike' ? "text-[#22c55e]" : "text-[#ef4444]"}>{a.type}</span></div>
                    <div>Rev: <span className="text-[#ddd]">₹{(a.revenue / 1000).toFixed(1)}k</span></div>
                    <div>Z-Scr: <span className="text-[#a855f7]">{a.z_score.toFixed(1)}</span></div>
                    <div>Dev: <span className="text-[#eab308]">{a.deviation_pct > 0 ? '+' : ''}{a.deviation_pct}%</span></div>
                  </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export function CustomerClustersList({ data }) {
  if (!data?.length) return (
    <div className="bg-[#1a1a1a] p-3 flex-1">
      <h3 className="text-xs font-semibold text-[#ccc] mb-2 border-b border-[#333] pb-1 uppercase tracking-wider">
        Customer Clusters
      </h3>
      <div className="text-[#666] text-xs py-4 text-center">No clusters available.</div>
    </div>
  );

  const topCustomers = data.slice(0, 10);

  return (
    <div className="bg-[#1a1a1a] p-3 flex-1 overflow-auto">
      <h3 className="text-xs font-semibold text-[#ccc] mb-2 border-b border-[#333] pb-1 uppercase tracking-wider">
        Clusters (K-Means)
      </h3>
      <div className="overflow-x-auto">
        <table className="w-full text-[10px] leading-tight">
          <tbody>
            {topCustomers.map((c, i) => (
              <tr key={i} className="border-b border-[#222]">
                <td className="py-2">
                  <div className="text-[#ccc] font-medium mb-1 truncate max-w-[120px]" title={c.customer_name}>{c.customer_name}</div>
                  <div className="grid grid-cols-2 gap-1 text-[#aaa]">
                    <div>Seg: <span className="text-[#3b82f6]">{c.segment}</span></div>
                    <div>Rev: <span className="text-[#ddd]">₹{(c.total_spent / 1000).toFixed(1)}k</span></div>
                  </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export function RecommendationsList({ data }) {
  if (!data?.length) return (
    <div className="bg-[#1a1a1a] p-3 flex-1">
      <h3 className="text-xs font-semibold text-[#ccc] mb-2 border-b border-[#333] pb-1 uppercase tracking-wider">
        Recommendations
      </h3>
      <div className="text-[#666] text-xs py-4 text-center">No recommendations.</div>
    </div>
  );

  return (
    <div className="bg-[#1a1a1a] p-3 flex-1 overflow-auto">
      <h3 className="text-xs font-semibold text-[#ccc] mb-2 border-b border-[#333] pb-1 uppercase tracking-wider">
        Assoc Rules (Freq Bought)
      </h3>
      <div className="overflow-x-auto">
        <table className="w-full text-[10px] leading-tight">
          <tbody>
            {data.map((r, i) => (
              <tr key={i} className="border-b border-[#222]">
                <td className="py-2">
                  <div className="text-[#aaa] truncate max-w-[150px] font-bold text-xs mb-1" title={r.rule}>{r.rule}</div>
                  <div className="grid grid-cols-2 gap-x-1 gap-y-0.5 text-[#888]">
                    <div>Freq: <span className="text-[#ddd]">{r.frequency}x</span></div>
                    <div>Supp: <span className="text-[#3b82f6]">{r.support_pct}%</span></div>
                    <div className="col-span-2">Conf: <span className="text-[#22c55e]">{r.confidence_pct}%</span></div>
                  </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
