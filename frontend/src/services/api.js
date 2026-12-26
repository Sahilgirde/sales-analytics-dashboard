// src/services/api.js
// ------------------
// Centralised API client. All backend calls go through these functions.
// Base URL is read from the environment (or defaults to localhost:8000).

const BASE_URL = process.env.REACT_APP_API_URL || "http://localhost:8000/api/v1";

/**
 * Generic fetch wrapper with error handling.
 * @param {string} endpoint - API path (e.g. "/total-revenue")
 * @param {object} options  - fetch options override
 */
async function apiFetch(endpoint, options = {}) {
  const token = localStorage.getItem("token");
  const headers = { 
    "Content-Type": "application/json", 
    ...(token && { Authorization: `Bearer ${token}` }),
    ...options.headers 
  };

  const response = await fetch(`${BASE_URL}${endpoint}`, {
    ...options,
    headers,
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: "Unknown error" }));
    throw new Error(error.detail || `HTTP ${response.status}`);
  }

  return response.json();
}

// ── Upload ──────────────────────────────────────────────────────────────────

/**
 * Upload a CSV file. Returns { dataset_id, meta, ... }.
 * @param {File} file - The CSV File object from the file input
 */
export async function uploadDataset(file) {
  const formData = new FormData();
  formData.append("file", file);

  const token = localStorage.getItem("token");
  const response = await fetch(`${BASE_URL}/upload-dataset`, {
    method: "POST",
    headers: {
      ...(token && { Authorization: `Bearer ${token}` })
    },
    body: formData, // No Content-Type header — browser sets multipart boundary
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: "Upload failed" }));
    throw new Error(error.detail || `HTTP ${response.status}`);
  }

  return response.json();
}

// ── Analytics ───────────────────────────────────────────────────────────────

/**
 * Build a query string from a filters object, omitting null/undefined values.
 */
function buildQuery(params = {}) {
  const qs = Object.entries(params)
    .filter(([, v]) => v != null && v !== "" && v !== "all")
    .map(([k, v]) => `${encodeURIComponent(k)}=${encodeURIComponent(v)}`)
    .join("&");
  return qs ? `?${qs}` : "";
}

export async function fetchKPISummary(datasetId, filters = {}) {
  const q = buildQuery({ dataset_id: datasetId, ...filters });
  return apiFetch(`/total-revenue${q}`);
}

export async function fetchTopProducts(datasetId, topN = 10, filters = {}) {
  const q = buildQuery({ dataset_id: datasetId, top_n: topN, ...filters });
  return apiFetch(`/top-products${q}`);
}

export async function fetchMonthlySales(datasetId, filters = {}) {
  const q = buildQuery({ dataset_id: datasetId, ...filters });
  return apiFetch(`/monthly-sales${q}`);
}

export async function fetchDailySales(datasetId, filters = {}) {
  const q = buildQuery({ dataset_id: datasetId, ...filters });
  return apiFetch(`/daily-sales${q}`);
}

export async function fetchDayOfWeek(datasetId, filters = {}) {
  const q = buildQuery({ dataset_id: datasetId, ...filters });
  return apiFetch(`/day-of-week${q}`);
}

export async function fetchRegionSales(datasetId, filters = {}) {
  const q = buildQuery({ dataset_id: datasetId, ...filters });
  return apiFetch(`/region-sales${q}`);
}

export async function fetchCustomerInsights(datasetId, filters = {}) {
  const q = buildQuery({ dataset_id: datasetId, ...filters });
  return apiFetch(`/customer-insights${q}`);
}

export async function fetchCategoryBreakdown(datasetId, filters = {}) {
  const q = buildQuery({ dataset_id: datasetId, ...filters });
  return apiFetch(`/category-breakdown${q}`);
}

export async function fetchGrowthTrends(datasetId, filters = {}) {
  const q = buildQuery({ dataset_id: datasetId, ...filters });
  return apiFetch(`/growth-trends${q}`);
}

export async function fetchFilterOptions(datasetId) {
  return apiFetch(`/filter-options?dataset_id=${datasetId}`);
}

export async function fetchDatasets() {
  return apiFetch("/datasets");
}

export async function fetchForecast(datasetId) {
  return apiFetch(`/forecast?dataset_id=${datasetId}`);
}

export async function fetchRawData(datasetId, page = 1, limit = 50) {
  return apiFetch(`/raw-data?dataset_id=${datasetId}&page=${page}&limit=${limit}`);
}

export async function fetchCustomerSegments(datasetId) {
  return apiFetch(`/customer-segments?dataset_id=${datasetId}`);
}

export async function fetchAnomalies(datasetId) {
  return apiFetch(`/anomalies?dataset_id=${datasetId}`);
}

export async function fetchRecommendations(datasetId) {
  return apiFetch(`/recommendations?dataset_id=${datasetId}`);
}

export async function sendChatQuery(datasetId, query) {
  const q = buildQuery({ dataset_id: datasetId, q: query });
  return apiFetch(`/chat${q}`);
}

// ── Auth ─────────────────────────────────────────────────────────────────────

export async function loginUser(email, password) {
  const formData = new URLSearchParams();
  formData.append("username", email);
  formData.append("password", password);
  
  const response = await fetch(`${BASE_URL}/auth/login`, {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: formData.toString()
  });
  
  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: "Login failed" }));
    throw new Error(error.detail || `HTTP ${response.status}`);
  }
  return response.json();
}

export async function registerUser(email, password) {
  return apiFetch("/auth/register", {
    method: "POST",
    body: JSON.stringify({ email, password })
  });
}

// ── Report Download ──────────────────────────────────────────────────────────

/**
 * Trigger a PDF report download directly in the browser.
 */
export async function downloadReport(datasetId, filters = {}) {
  const q = buildQuery({ dataset_id: datasetId, ...filters });
  const url = `${BASE_URL}/download-report${q}`;

  const response = await fetch(url);
  if (!response.ok) throw new Error("Report generation failed");

  const blob = await response.blob();
  const objectUrl = URL.createObjectURL(blob);

  const anchor = document.createElement("a");
  anchor.href = objectUrl;
  anchor.download = `sales_report_${datasetId.slice(0, 8)}.pdf`;
  anchor.click();
  URL.revokeObjectURL(objectUrl);
}
