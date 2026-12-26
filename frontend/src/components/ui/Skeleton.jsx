import React from "react";

export function SkeletonCard() {
  return (
    <div className="bg-[#1a1a1a] p-3 animate-pulse h-24 flex flex-col justify-between">
      <div className="w-1/2 h-3 bg-[#333] mx-auto"></div>
      <div className="w-3/4 h-6 bg-[#333] mx-auto"></div>
    </div>
  );
}

export function SkeletonChart({ height = "h-[150px]" }) {
  return (
    <div className={`bg-[#1a1a1a] p-3 animate-pulse flex flex-col ${height}`}>
      <div className="w-1/3 h-3 bg-[#333] mb-4 mx-auto"></div>
      <div className="flex-1 bg-[#222]"></div>
    </div>
  );
}

export function SkeletonTable() {
  return (
    <div className="bg-[#1a1a1a] p-3 animate-pulse h-60 flex flex-col">
      <div className="w-1/2 h-3 bg-[#333] mb-4"></div>
      <div className="space-y-2 flex-1">
        {[...Array(5)].map((_, i) => (
          <div key={i} className="flex flex-col border-b border-[#222] pb-2 gap-1">
            <div className="w-1/3 h-2 bg-[#333]"></div>
            <div className="w-2/3 h-2 bg-[#333]"></div>
          </div>
        ))}
      </div>
    </div>
  );
}
