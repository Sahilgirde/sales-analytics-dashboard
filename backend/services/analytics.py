"""
services/analytics.py
---------------------
All data analysis logic lives here. Each function receives a Pandas
DataFrame (already cleaned by preprocessing.py) and returns a Python
dict/list ready to be serialised as JSON by FastAPI.
"""

import pandas as pd
import numpy as np
from typing import Optional


# ── Helpers ───────────────────────────────────────────────────────────────────

def _safe_round(value, decimals: int = 2):
    """Round a value safely, returning 0 for NaN / Inf."""
    try:
        result = round(float(value), decimals)
        return result if np.isfinite(result) else 0.0
    except (TypeError, ValueError):
        return 0.0


def _apply_filters(
    df: pd.DataFrame,
    region: Optional[str] = None,
    category: Optional[str] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
) -> pd.DataFrame:
    """Apply optional dashboard filters to the DataFrame."""
    if region and region.lower() != "all":
        df = df[df["region"].str.lower() == region.lower()]
    if category and category.lower() != "all":
        df = df[df["category"].str.lower() == category.lower()]
    if start_date:
        df = df[df["date"] >= pd.to_datetime(start_date)]
    if end_date:
        df = df[df["date"] <= pd.to_datetime(end_date)]
    return df


# ── 1. KPI Summary ────────────────────────────────────────────────────────────

def compute_kpi_summary(df: pd.DataFrame, **filters) -> dict:
    """
    Compute top-level KPIs shown on the dashboard summary cards.

    Returns:
        total_revenue, total_profit, total_orders, total_customers,
        avg_order_value, profit_margin, revenue_growth
    """
    df = _apply_filters(df, **filters)

    if df.empty:
        return _empty_kpi()

    total_revenue = _safe_round(df["revenue"].sum())
    total_profit = _safe_round(df["profit"].sum())
    total_orders = int(df["order_id"].nunique())
    total_customers = int(df["customer_name"].nunique())
    avg_order_value = _safe_round(total_revenue / total_orders) if total_orders else 0
    profit_margin = _safe_round((total_profit / total_revenue) * 100) if total_revenue else 0

    # Month-over-Month revenue growth (last month vs previous month)
    monthly = df.groupby("month")["revenue"].sum().sort_index()
    if len(monthly) >= 2:
        last, prev = monthly.iloc[-1], monthly.iloc[-2]
        revenue_growth = _safe_round(((last - prev) / prev) * 100) if prev else 0
    else:
        revenue_growth = 0.0

    return {
        "total_revenue": total_revenue,
        "total_profit": total_profit,
        "total_orders": total_orders,
        "total_customers": total_customers,
        "avg_order_value": avg_order_value,
        "profit_margin": profit_margin,
        "revenue_growth": revenue_growth,
    }


def _empty_kpi() -> dict:
    return {
        "total_revenue": 0, "total_profit": 0, "total_orders": 0,
        "total_customers": 0, "avg_order_value": 0,
        "profit_margin": 0, "revenue_growth": 0,
    }


# ── 2. Top Products ────────────────────────────────────────────────────────────

def compute_top_products(df: pd.DataFrame, top_n: int = 10, **filters) -> list:
    """
    Rank products by total revenue.

    Returns list of dicts with: product_name, total_revenue,
    total_quantity, total_profit, avg_discount.
    """
    df = _apply_filters(df, **filters)

    if df.empty:
        return []

    grouped = (
        df.groupby("product_name")
        .agg(
            total_revenue=("revenue", "sum"),
            total_quantity=("quantity", "sum"),
            total_profit=("profit", "sum"),
            avg_discount=("discount", "mean"),
        )
        .reset_index()
        .sort_values("total_revenue", ascending=False)
        .head(top_n)
    )

    return [
        {
            "product_name": row["product_name"],
            "total_revenue": _safe_round(row["total_revenue"]),
            "total_quantity": int(row["total_quantity"]),
            "total_profit": _safe_round(row["total_profit"]),
            "avg_discount": _safe_round(row["avg_discount"] * 100),  # as %
        }
        for _, row in grouped.iterrows()
    ]


# ── 3. Monthly Sales Trend ─────────────────────────────────────────────────────

def compute_monthly_sales(df: pd.DataFrame, **filters) -> list:
    """
    Aggregate revenue, profit, and order count by calendar month.
    Also compute Month-over-Month revenue growth percentage.

    Returns list sorted ascending by month.
    """
    df = _apply_filters(df, **filters)

    if df.empty:
        return []

    monthly = (
        df.groupby(["month", "month_label"])
        .agg(
            revenue=("revenue", "sum"),
            profit=("profit", "sum"),
            orders=("order_id", "nunique"),
        )
        .reset_index()
        .sort_values("month")
    )

    # Calculate MoM growth
    monthly["growth_pct"] = monthly["revenue"].pct_change() * 100
    monthly["growth_pct"] = monthly["growth_pct"].replace([np.inf, -np.inf], None)

    result = []
    for _, row in monthly.iterrows():
        growth = None if pd.isna(row["growth_pct"]) else _safe_round(row["growth_pct"])
        result.append({
            "month": row["month"],
            "month_label": row["month_label"],
            "revenue": _safe_round(row["revenue"]),
            "profit": _safe_round(row["profit"]),
            "orders": int(row["orders"]),
            "growth_pct": growth,
        })

    return result


# ── 3.1 Daily Sales Trend & Day of Week ─────────────────────────────────────────

def compute_daily_sales(df: pd.DataFrame, **filters) -> list:
    """
    Aggregate revenue and profit by exact date for high-resolution tracking.
    """
    df = _apply_filters(df, **filters)

    if df.empty:
        return []

    daily = (
        df.groupby("date")
        .agg(revenue=("revenue", "sum"), profit=("profit", "sum"))
        .reset_index()
        .sort_values("date")
    )
    
    # Downsample if too many data points (e.g., > 100) to keep UI fast
    if len(daily) > 100:
        daily = daily.iloc[::len(daily)//100]

    return [
        {
            "date": row["date"].strftime("%Y-%m-%d"),
            "revenue": _safe_round(row["revenue"]),
            "profit": _safe_round(row["profit"]),
        }
        for _, row in daily.iterrows()
    ]


def compute_day_of_week(df: pd.DataFrame, **filters) -> list:
    """
    Aggregate total revenue by Day of Week to find actionable patterns.
    """
    df = _apply_filters(df, **filters)

    if df.empty:
        return []

    # Extract Day of Week (0=Monday, 6=Sunday)
    df_copy = df.copy()
    df_copy["dow"] = df_copy["date"].dt.dayofweek
    df_copy["day_name"] = df_copy["date"].dt.day_name()

    dow = (
        df_copy.groupby(["dow", "day_name"])
        .agg(revenue=("revenue", "sum"))
        .reset_index()
        .sort_values("dow")
    )

    return [
        {
            "day": row["day_name"],
            "revenue": _safe_round(row["revenue"])
        }
        for _, row in dow.iterrows()
    ]


# ── 4. Region-wise Sales ──────────────────────────────────────────────────────

def compute_region_sales(df: pd.DataFrame, **filters) -> list:
    """
    Aggregate revenue, profit, and order count by region.
    Also includes each region's percentage share of total revenue.
    """
    df = _apply_filters(df, **filters)

    if df.empty:
        return []

    total_rev = df["revenue"].sum()

    grouped = (
        df.groupby("region")
        .agg(
            total_revenue=("revenue", "sum"),
            total_orders=("order_id", "nunique"),
            total_profit=("profit", "sum"),
        )
        .reset_index()
        .sort_values("total_revenue", ascending=False)
    )

    return [
        {
            "region": row["region"],
            "total_revenue": _safe_round(row["total_revenue"]),
            "total_orders": int(row["total_orders"]),
            "total_profit": _safe_round(row["total_profit"]),
            "revenue_pct": _safe_round((row["total_revenue"] / total_rev) * 100) if total_rev else 0,
        }
        for _, row in grouped.iterrows()
    ]


# ── 5. Customer Insights ──────────────────────────────────────────────────────

def compute_customer_insights(df: pd.DataFrame, **filters) -> dict:
    """
    Break down sales by customer segment and surface top customers.

    Returns:
        segments     : List of segment-level aggregations
        top_customers: List of top-10 customers by revenue
    """
    df = _apply_filters(df, **filters)

    if df.empty:
        return {"segments": [], "top_customers": []}

    # Segment breakdown
    seg = (
        df.groupby("customer_segment")
        .agg(
            total_revenue=("revenue", "sum"),
            order_count=("order_id", "nunique"),
        )
        .reset_index()
    )
    seg["avg_order_value"] = seg["total_revenue"] / seg["order_count"]

    segments = [
        {
            "segment": row["customer_segment"],
            "total_revenue": _safe_round(row["total_revenue"]),
            "order_count": int(row["order_count"]),
            "avg_order_value": _safe_round(row["avg_order_value"]),
        }
        for _, row in seg.iterrows()
    ]

    # Top customers
    top_cust = (
        df.groupby("customer_name")
        .agg(total_revenue=("revenue", "sum"), orders=("order_id", "nunique"))
        .reset_index()
        .sort_values("total_revenue", ascending=False)
        .head(10)
    )

    top_customers = [
        {
            "customer_name": row["customer_name"],
            "total_revenue": _safe_round(row["total_revenue"]),
            "orders": int(row["orders"]),
        }
        for _, row in top_cust.iterrows()
    ]

    return {"segments": segments, "top_customers": top_customers}


# ── 6. Category Breakdown ─────────────────────────────────────────────────────

def compute_category_breakdown(df: pd.DataFrame, **filters) -> list:
    """Aggregate revenue, profit, and order count by product category."""
    df = _apply_filters(df, **filters)

    if df.empty:
        return []

    grouped = (
        df.groupby("category")
        .agg(
            total_revenue=("revenue", "sum"),
            total_profit=("profit", "sum"),
            order_count=("order_id", "nunique"),
        )
        .reset_index()
        .sort_values("total_revenue", ascending=False)
    )

    return [
        {
            "category": row["category"],
            "total_revenue": _safe_round(row["total_revenue"]),
            "total_profit": _safe_round(row["total_profit"]),
            "order_count": int(row["order_count"]),
            "profit_margin": _safe_round(
                (row["total_profit"] / row["total_revenue"]) * 100
            ) if row["total_revenue"] else 0,
        }
        for _, row in grouped.iterrows()
    ]


# ── 7. Sales Growth Trends ────────────────────────────────────────────────────

def compute_growth_trends(df: pd.DataFrame, **filters) -> dict:
    """
    Compute week-over-week and quarter-over-quarter growth metrics.
    """
    df = _apply_filters(df, **filters)

    if df.empty:
        return {"weekly": [], "quarterly": []}

    # Weekly aggregation
    df["week"] = df["date"].dt.to_period("W").astype(str)
    weekly = (
        df.groupby("week")["revenue"]
        .sum()
        .reset_index()
        .sort_values("week")
    )
    weekly["growth_pct"] = weekly["revenue"].pct_change() * 100

    weekly_data = [
        {
            "week": row["week"],
            "revenue": _safe_round(row["revenue"]),
            "growth_pct": None if pd.isna(row["growth_pct"]) else _safe_round(row["growth_pct"]),
        }
        for _, row in weekly.iterrows()
    ]

    # Quarterly aggregation
    df["quarter"] = df["date"].dt.to_period("Q").astype(str)
    quarterly = (
        df.groupby("quarter")
        .agg(revenue=("revenue", "sum"), profit=("profit", "sum"))
        .reset_index()
        .sort_values("quarter")
    )
    quarterly["growth_pct"] = quarterly["revenue"].pct_change() * 100

    quarterly_data = [
        {
            "quarter": row["quarter"],
            "revenue": _safe_round(row["revenue"]),
            "profit": _safe_round(row["profit"]),
            "growth_pct": None if pd.isna(row["growth_pct"]) else _safe_round(row["growth_pct"]),
        }
        for _, row in quarterly.iterrows()
    ]

    return {"weekly": weekly_data, "quarterly": quarterly_data}


# ── 8. Filter Options ─────────────────────────────────────────────────────────

def get_filter_options(df: pd.DataFrame) -> dict:
    """Return available filter values for the frontend dropdowns."""
    return {
        "regions": sorted(df["region"].dropna().unique().tolist()),
        "categories": sorted(df["category"].dropna().unique().tolist()),
        "date_range": {
            "min": df["date"].min().strftime("%Y-%m-%d"),
            "max": df["date"].max().strftime("%Y-%m-%d"),
        },
    }
