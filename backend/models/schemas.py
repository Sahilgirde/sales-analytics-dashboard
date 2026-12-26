"""
models/schemas.py
-----------------
Pydantic data models (schemas) for request/response validation.
These define the shape of all data flowing in and out of the API.
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


# ── Upload & Dataset ─────────────────────────────────────────────────────────

class DatasetMeta(BaseModel):
    """Metadata stored for each uploaded dataset."""
    dataset_id: str
    filename: str
    rows: int
    columns: int
    uploaded_at: datetime
    size_kb: float
    column_names: List[str]


class UploadResponse(BaseModel):
    """Response returned after a successful dataset upload."""
    success: bool
    message: str
    dataset_id: str
    meta: DatasetMeta


# ── KPI Summary ──────────────────────────────────────────────────────────────

class KPISummary(BaseModel):
    """High-level key performance indicators for the dashboard."""
    total_revenue: float = Field(..., description="Sum of all order revenues")
    total_profit: float = Field(..., description="Total profit after costs and discounts")
    total_orders: int = Field(..., description="Number of distinct orders")
    total_customers: int = Field(..., description="Number of unique customers")
    avg_order_value: float = Field(..., description="Mean revenue per order")
    profit_margin: float = Field(..., description="Overall profit margin percentage")
    revenue_growth: float = Field(..., description="MoM revenue growth percentage")


# ── Top Products ─────────────────────────────────────────────────────────────

class ProductSales(BaseModel):
    """Sales breakdown per product."""
    product_name: str
    total_revenue: float
    total_quantity: int
    total_profit: float
    avg_discount: float


class TopProductsResponse(BaseModel):
    products: List[ProductSales]


# ── Monthly Sales ─────────────────────────────────────────────────────────────

class MonthlySalesPoint(BaseModel):
    """Revenue and profit for a single month."""
    month: str           # e.g., "2024-01"
    month_label: str     # e.g., "Jan 2024"
    revenue: float
    profit: float
    orders: int
    growth_pct: Optional[float] = None   # MoM growth vs previous month


class MonthlySalesResponse(BaseModel):
    data: List[MonthlySalesPoint]


# ── Region Sales ──────────────────────────────────────────────────────────────

class RegionSales(BaseModel):
    region: str
    total_revenue: float
    total_orders: int
    total_profit: float
    revenue_pct: float   # Percentage share of total revenue


class RegionSalesResponse(BaseModel):
    regions: List[RegionSales]


# ── Customer Insights ─────────────────────────────────────────────────────────

class CustomerSegmentData(BaseModel):
    segment: str
    total_revenue: float
    order_count: int
    avg_order_value: float


class CustomerInsightsResponse(BaseModel):
    segments: List[CustomerSegmentData]
    top_customers: List[Dict[str, Any]]


# ── Category Breakdown ───────────────────────────────────────────────────────

class CategoryData(BaseModel):
    category: str
    total_revenue: float
    total_profit: float
    order_count: int
    profit_margin: float


class CategoryResponse(BaseModel):
    categories: List[CategoryData]


# ── Filter Parameters ─────────────────────────────────────────────────────────

class FilterParams(BaseModel):
    """Query parameters for filtering dashboard data."""
    dataset_id: str
    region: Optional[str] = None
    category: Optional[str] = None
    start_date: Optional[str] = None   # YYYY-MM-DD
    end_date: Optional[str] = None     # YYYY-MM-DD


# ── Generic Response ──────────────────────────────────────────────────────────

class ErrorResponse(BaseModel):
    success: bool = False
    message: str
    detail: Optional[str] = None
