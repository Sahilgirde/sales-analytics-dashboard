// src/hooks/useDashboard.js
// -------------------------
// Central data-fetching hook for the analytics dashboard.
// Manages loading states, error handling, and filter-driven refetches.

import { useState, useEffect, useCallback } from "react";
import {
  fetchKPISummary,
  fetchTopProducts,
  fetchMonthlySales,
  fetchRegionSales,
  fetchCustomerInsights,
  fetchCategoryBreakdown,
  fetchGrowthTrends,
  fetchFilterOptions,
  fetchForecast,
  fetchRawData,
  fetchCustomerSegments,
  fetchAnomalies,
  fetchRecommendations,
  fetchDailySales,
  fetchDayOfWeek,
} from "../services/api";

const initialState = {
  kpi: null,
  topProducts: [],
  monthlySales: [],
  regionSales: [],
  customerInsights: null,
  categoryBreakdown: [],
  growthTrends: null,
  filterOptions: null,
  forecast: [],
  rawData: null,
  customerSegments: [],
  anomalies: [],
  recommendations: [],
  dailySales: [],
  dayOfWeek: [],
};

export function useDashboard(datasetId) {
  const [data, setData] = useState(initialState);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Active filter state
  const [filters, setFilters] = useState({
    region: null,
    category: null,
    start_date: null,
    end_date: null,
  });

  // ── Load all dashboard data ──────────────────────────────────────────────
  const loadAll = useCallback(async () => {
    if (!datasetId) return;

    setLoading(true);
    setError(null);

    try {
      // Fan out all requests in parallel for performance
      const [
        kpiRes,
        productsRes,
        monthlyRes,
        regionRes,
        customerRes,
        categoryRes,
        growthRes,
        filterRes,
        forecastRes,
        rawRes,
        segmentsRes,
        anomaliesRes,
        recsRes,
        dailyRes,
        dowRes,
      ] = await Promise.all([
        fetchKPISummary(datasetId, filters),
        fetchTopProducts(datasetId, 10, filters),
        fetchMonthlySales(datasetId, filters),
        fetchRegionSales(datasetId, filters),
        fetchCustomerInsights(datasetId, filters),
        fetchCategoryBreakdown(datasetId, filters),
        fetchGrowthTrends(datasetId, filters),
        fetchFilterOptions(datasetId),
        fetchForecast(datasetId),
        fetchRawData(datasetId, 1, 50),
        fetchCustomerSegments(datasetId),
        fetchAnomalies(datasetId),
        fetchRecommendations(datasetId),
        fetchDailySales(datasetId, filters),
        fetchDayOfWeek(datasetId, filters),
      ]);

      setData({
        kpi: kpiRes.data,
        topProducts: productsRes.data,
        monthlySales: monthlyRes.data,
        regionSales: regionRes.data,
        customerInsights: customerRes.data,
        categoryBreakdown: categoryRes.data,
        growthTrends: growthRes.data,
        filterOptions: filterRes.data,
        forecast: forecastRes.data,
        rawData: rawRes,
        customerSegments: segmentsRes.data || [],
        anomalies: anomaliesRes.data || [],
        recommendations: recsRes.data || [],
        dailySales: dailyRes.data || [],
        dayOfWeek: dowRes.data || [],
      });
    } catch (err) {
      setError(err.message || "Failed to load dashboard data");
    } finally {
      setLoading(false);
    }
  }, [datasetId, filters]);

  // Reload whenever datasetId or filters change
  useEffect(() => {
    loadAll();
  }, [loadAll]);

  // ── Filter updater ───────────────────────────────────────────────────────
  const updateFilter = useCallback((key, value) => {
    setFilters((prev) => ({ ...prev, [key]: value || null }));
  }, []);

  const clearFilters = useCallback(() => {
    setFilters({ region: null, category: null, start_date: null, end_date: null });
  }, []);

  return {
    data,
    loading,
    error,
    filters,
    updateFilter,
    clearFilters,
    refetch: loadAll,
  };
}
