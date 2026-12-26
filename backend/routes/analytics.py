"""
routes/analytics.py
-------------------
All API route handlers for the Sales Analytics Dashboard.
Organised into two groups:
  • /upload  — dataset ingestion
  • /analytics/* — analysis endpoints (all require ?dataset_id=...)
"""

import json
import pandas as pd
from fastapi import APIRouter, UploadFile, File, HTTPException, Query, Depends
from fastapi.responses import StreamingResponse
import io

import os
from sqlalchemy.orm import Session
from database.connection import get_db
from models.sql_models import DatasetMetadata, User
from services.auth import get_current_user
from services.ai_analytics import cluster_customers, detect_anomalies, get_product_recommendations, predict_sales_forecast
from services.preprocessing import load_and_validate, dataframe_to_records
from services.analytics import (
    compute_kpi_summary,
    compute_top_products,
    compute_monthly_sales,
    compute_region_sales,
    compute_customer_insights,
    compute_category_breakdown,
    compute_growth_trends,
    get_filter_options,
    compute_daily_sales,
    compute_day_of_week,
)
from services.report import generate_pdf_report
from services.chat_bot import process_chat_query

router = APIRouter()

# ── In-memory DataFrame cache (dataset_id → pd.DataFrame) ────────────────────
# In production, replace with Redis or re-hydrate from MongoDB.
_df_cache: dict[str, pd.DataFrame] = {}


# ════════════════════════════════════════════════════════════════════════════════
# UPLOAD
# ════════════════════════════════════════════════════════════════════════════════

@router.post("/upload-dataset", tags=["Upload"])
async def upload_dataset(
    file: UploadFile = File(...), 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Accept a CSV file, clean it, and store metadata + records in MongoDB.

    Returns the dataset_id used for all subsequent analytics calls.
    """
    # ── Validate file type ────────────────────────────────────────────────────
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are accepted.")

    file_bytes = await file.read()
    if len(file_bytes) == 0:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")

    # ── Preprocess ────────────────────────────────────────────────────────────
    try:
        df, meta = load_and_validate(file_bytes, file.filename)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))

    dataset_id = meta["dataset_id"]

    # ── Cache DataFrame in memory ─────────────────────────────────────────────
    _df_cache[dataset_id] = df

    # ── Persist to SQLite & Disk ──────────────────────────────────────────────
    # Save CSV to disk
    os.makedirs("dataset_files", exist_ok=True)
    df.to_csv(f"dataset_files/{dataset_id}.csv", index=False)

    # Store metadata in SQLite
    new_dataset = DatasetMetadata(
        id=dataset_id,
        filename=meta["filename"],
        rows=meta["rows"],
        columns=meta["columns"],
        owner_id=current_user.id
    )
    db.add(new_dataset)
    db.commit()

    return {
        "success": True,
        "message": f"Dataset uploaded successfully. {len(df)} rows processed.",
        "dataset_id": dataset_id,
        "meta": {
            "filename": meta["filename"],
            "rows": meta["rows"],
            "columns": meta["columns"],
            "size_kb": meta["size_kb"],
            "column_names": meta["column_names"],
        },
    }


# ════════════════════════════════════════════════════════════════════════════════
# HELPER — load DataFrame from cache or SQlite 
# ════════════════════════════════════════════════════════════════════════════════

async def _get_df(dataset_id: str) -> pd.DataFrame:
    """
    Return the DataFrame for a given dataset_id.
    Checks in-memory cache first, then re-hydrates from MongoDB if needed.
    """
    if dataset_id in _df_cache:
        return _df_cache[dataset_id]

    # Re-hydrate from Disk
    filepath = f"dataset_files/{dataset_id}.csv"
    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail=f"Dataset '{dataset_id}' not found.")

    df = pd.read_csv(filepath)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    _df_cache[dataset_id] = df
    return df


# ════════════════════════════════════════════════════════════════════════════════
# ANALYTICS ENDPOINTS
# ════════════════════════════════════════════════════════════════════════════════

@router.get("/total-revenue", tags=["Analytics"])
async def total_revenue(
    dataset_id: str = Query(..., description="ID returned from /upload-dataset"),
    region: str = Query(None),
    category: str = Query(None),
    start_date: str = Query(None, description="YYYY-MM-DD"),
    end_date: str = Query(None, description="YYYY-MM-DD"),
):
    """Return KPI summary including total revenue, profit, and growth metrics."""
    df = await _get_df(dataset_id)
    filters = dict(region=region, category=category, start_date=start_date, end_date=end_date)
    return {"success": True, "data": compute_kpi_summary(df, **filters)}


@router.get("/top-products", tags=["Analytics"])
async def top_products(
    dataset_id: str = Query(...),
    top_n: int = Query(10, ge=1, le=50),
    region: str = Query(None),
    category: str = Query(None),
    start_date: str = Query(None),
    end_date: str = Query(None),
):
    """Return the top N products ranked by total revenue."""
    df = await _get_df(dataset_id)
    filters = dict(region=region, category=category, start_date=start_date, end_date=end_date)
    return {"success": True, "data": compute_top_products(df, top_n=top_n, **filters)}


@router.get("/monthly-sales", tags=["Analytics"])
async def monthly_sales(
    dataset_id: str = Query(...),
    region: str = Query(None),
    category: str = Query(None),
    start_date: str = Query(None),
    end_date: str = Query(None),
):
    """Return monthly revenue, profit, and MoM growth trend."""
    df = await _get_df(dataset_id)
    filters = dict(region=region, category=category, start_date=start_date, end_date=end_date)
    return {"success": True, "data": compute_monthly_sales(df, **filters)}


@router.get("/region-sales", tags=["Analytics"])
async def region_sales(
    dataset_id: str = Query(...),
    start_date: str = Query(None),
    end_date: str = Query(None),
):
    """Return revenue and profit breakdown by region."""
    df = await _get_df(dataset_id)
    filters = dict(start_date=start_date, end_date=end_date)
    return {"success": True, "data": compute_region_sales(df, **filters)}


@router.get("/customer-insights", tags=["Analytics"])
async def customer_insights(
    dataset_id: str = Query(...),
    region: str = Query(None),
    start_date: str = Query(None),
    end_date: str = Query(None),
):
    """Return customer segment breakdown and top customers."""
    df = await _get_df(dataset_id)
    filters = dict(region=region, start_date=start_date, end_date=end_date)
    return {"success": True, "data": compute_customer_insights(df, **filters)}


@router.get("/category-breakdown", tags=["Analytics"])
async def category_breakdown(
    dataset_id: str = Query(...),
    region: str = Query(None),
    start_date: str = Query(None),
    end_date: str = Query(None),
):
    """Return revenue and profit breakdown by product category."""
    df = await _get_df(dataset_id)
    filters = dict(region=region, start_date=start_date, end_date=end_date)
    return {"success": True, "data": compute_category_breakdown(df, **filters)}


@router.get("/growth-trends", tags=["Analytics"])
async def growth_trends(
    dataset_id: str = Query(...),
    region: str = Query(None),
    category: str = Query(None),
):
    """Return weekly and quarterly growth trend data."""
    df = await _get_df(dataset_id)
    filters = dict(region=region, category=category)
    return {"success": True, "data": compute_growth_trends(df, **filters)}


@router.get("/filter-options", tags=["Analytics"])
async def filter_options(dataset_id: str = Query(...)):
    """Return available filter values (regions, categories, date range) for the dataset."""
    df = await _get_df(dataset_id)
    return {"success": True, "data": get_filter_options(df)}


@router.get("/daily-sales", tags=["Analytics"])
async def daily_sales(
    dataset_id: str = Query(...),
    region: str = Query(None),
    category: str = Query(None),
    start_date: str = Query(None),
    end_date: str = Query(None),
):
    """Return high resolution daily sales trend."""
    df = await _get_df(dataset_id)
    filters = dict(region=region, category=category, start_date=start_date, end_date=end_date)
    return {"success": True, "data": compute_daily_sales(df, **filters)}


@router.get("/day-of-week", tags=["Analytics"])
async def day_of_week(
    dataset_id: str = Query(...),
    region: str = Query(None),
    category: str = Query(None),
    start_date: str = Query(None),
    end_date: str = Query(None),
):
    """Return sales aggregated by day of the week."""
    df = await _get_df(dataset_id)
    filters = dict(region=region, category=category, start_date=start_date, end_date=end_date)
    return {"success": True, "data": compute_day_of_week(df, **filters)}


# ════════════════════════════════════════════════════════════════════════════════
# CHAT BOT
# ════════════════════════════════════════════════════════════════════════════════

@router.get("/chat", tags=["Analytics"])
async def chat_query(
    dataset_id: str = Query(...),
    q: str = Query(...),
    current_user: User = Depends(get_current_user)
):
    """Process a natural language query against the dataset."""
    df = await _get_df(dataset_id)
    response = process_chat_query(df, q)
    return {"success": True, "answer": response}


# ════════════════════════════════════════════════════════════════════════════════
# REPORT DOWNLOAD
# ════════════════════════════════════════════════════════════════════════════════

@router.get("/download-report", tags=["Report"])
async def download_report(
    dataset_id: str = Query(...),
    region: str = Query(None),
    category: str = Query(None),
    start_date: str = Query(None),
    end_date: str = Query(None),
):
    """
    Generate and stream a PDF analytics report for the current filter selection.
    """
    df = await _get_df(dataset_id)
    filters = dict(region=region, category=category, start_date=start_date, end_date=end_date)

    kpi = compute_kpi_summary(df, **filters)
    products = compute_top_products(df, top_n=10, **filters)
    regions = compute_region_sales(df, **filters)
    monthly = compute_monthly_sales(df, **filters)

    pdf_bytes = generate_pdf_report(kpi, products, regions, monthly)

    return StreamingResponse(
        io.BytesIO(pdf_bytes),
        media_type="application/pdf",
        headers={
            "Content-Disposition": f'attachment; filename="sales_report_{dataset_id[:8]}.pdf"'
        },
    )


# ════════════════════════════════════════════════════════════════════════════════
# DATASETS LIST
# ════════════════════════════════════════════════════════════════════════════════

@router.get("/datasets", tags=["Upload"])
async def list_datasets(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Return all previously uploaded datasets for the current user."""
    datasets = db.query(DatasetMetadata).filter(DatasetMetadata.owner_id == current_user.id).order_by(DatasetMetadata.uploaded_at.desc()).limit(20).all()
    return {"success": True, "data": datasets}

# ════════════════════════════════════════════════════════════════════════════════
# PREDICTIVE ML ENDPOINT
# ════════════════════════════════════════════════════════════════════════════════

@router.get("/forecast", tags=["Machine Learning"])
async def get_forecast(
    dataset_id: str = Query(...),
    current_user: User = Depends(get_current_user)
):
    """Predict future sales based on historical data."""
    df = await _get_df(dataset_id)
    predictions = predict_sales_forecast(df)
    return {"success": True, "data": predictions.get("forecast", [])}

@router.get("/customer-segments", tags=["Machine Learning"])
async def get_customer_segments(
    dataset_id: str = Query(...),
    current_user: User = Depends(get_current_user)
):
    """Cluster customers using K-Means."""
    df = await _get_df(dataset_id)
    clusters = cluster_customers(df)
    return {"success": True, "data": clusters}

@router.get("/anomalies", tags=["Machine Learning"])
async def get_anomalies(
    dataset_id: str = Query(...),
    current_user: User = Depends(get_current_user)
):
    """Detect anomalies in daily revenue."""
    df = await _get_df(dataset_id)
    anomalies = detect_anomalies(df)
    return {"success": True, "data": anomalies}

@router.get("/recommendations", tags=["Machine Learning"])
async def get_recommendations(
    dataset_id: str = Query(...),
    current_user: User = Depends(get_current_user)
):
    """Get frequent product combinations."""
    df = await _get_df(dataset_id)
    recommendations = get_product_recommendations(df)
    return {"success": True, "data": recommendations}

@router.get("/raw-data", tags=["Analytics"])
async def get_raw_data(
    dataset_id: str = Query(...),
    page: int = Query(1, ge=1),
    limit: int = Query(50, ge=1, le=500),
    current_user: User = Depends(get_current_user)
):
    """Paginated raw data for the frontend table."""
    df = await _get_df(dataset_id)
    
    # Calculate bounds
    start_idx = (page - 1) * limit
    end_idx = start_idx + limit
    
    # Slice dataframe and convert to dict
    subset = df.iloc[start_idx:end_idx]
    
    # Handle NaNs which JSON can't serialize
    subset = subset.fillna("")
    records = subset.to_dict(orient="records")
    
    return {
        "success": True,
        "page": page,
        "limit": limit,
        "total": len(df),
        "data": records
    }
