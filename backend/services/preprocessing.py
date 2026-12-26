"""
services/preprocessing.py
--------------------------
Handles CSV ingestion, data cleaning, and feature engineering.
All transformations are done in-memory with Pandas before results
are stored in MongoDB.
"""

import uuid
import pandas as pd
import numpy as np
import difflib
from datetime import datetime
from typing import Tuple, Dict, Any


# ── Required column names ──────────────────────────────────────────────────────
REQUIRED_COLUMNS = {
    "order_id", "date"
}

OPTIONAL_COLUMNS = {
    "product_name", "quantity", "unit_price", "region", "customer_name",
    "category", "discount", "cost_price", "customer_segment"
}

# ── Column Synonyms for Fuzzy Matching ─────────────────────────────────────────
COLUMN_SYNONYMS = {
    "order_id": ["order", "id", "transaction_id", "tx_id", "order_number", "invoice_no", "invoice", "transactionid"],
    "date": ["order_date", "timestamp", "created_at", "time", "date_time"],
    "product_name": ["product", "item", "item_name", "description", "goods", "productname", "brand", "cuisine"],
    "quantity": ["qty", "count", "amount", "number", "volume"],
    "unit_price": ["price", "cost", "unit_cost", "rate", "amount", "baseprice_inr", "unitprice_inr", "ordervalue_inr", "costfortwo_inr", "originalprice_inr"],
    "region": ["location", "area", "zone", "state", "country", "city", "territory"],
    "customer_name": ["customer", "client", "buyer", "user", "purchaser", "name", "customerid"],
    "category": ["type", "group", "class", "department"],
    "discount": ["reduction", "offer", "promo", "discount_amount", "discount_percentage", "discount_pct"],
    "cost_price": ["cost", "cogs", "buying_price", "purchase_price"],
    "customer_segment": ["segment", "customer_type", "user_group"]
}


def _map_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Intelligently map uploaded DataFrame columns to our expected schema
    using fuzzy matching and predefined synonyms.
    """
    mapped_columns = {}
    remaining_cols = list(df.columns)
    
    target_columns = list(REQUIRED_COLUMNS) + list(OPTIONAL_COLUMNS)
    
    for target in target_columns:
        best_match = None
        
        # 1. Exact Match
        if target in remaining_cols:
            best_match = target
        else:
            # 2. Check Synonyms exactly
            synonyms = COLUMN_SYNONYMS.get(target, [])
            for syn in synonyms:
                if syn in remaining_cols:
                    best_match = syn
                    break
            
            # 3. Fuzzy Match
            if not best_match:
                matches = difflib.get_close_matches(target, remaining_cols, n=1, cutoff=0.7)
                if matches:
                    best_match = matches[0]
                else:
                    for syn in synonyms:
                        matches = difflib.get_close_matches(syn, remaining_cols, n=1, cutoff=0.8)
                        if matches:
                            best_match = matches[0]
                            break
        
        if best_match:
            mapped_columns[best_match] = target
            remaining_cols.remove(best_match)
            
    return df.rename(columns=mapped_columns)


def load_and_validate(file_bytes: bytes, filename: str) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    Load CSV bytes into a DataFrame and validate required columns exist.

    Returns:
        df       : Cleaned DataFrame ready for analysis
        meta     : Dictionary of dataset metadata
    """
    # ── 1. Parse CSV ──────────────────────────────────────────────────────────
    try:
        df = pd.read_csv(
            pd.io.common.BytesIO(file_bytes),
            encoding="utf-8",
            on_bad_lines="skip",
        )
    except Exception as e:
        raise ValueError(f"Could not parse CSV file: {e}")

    # Normalise column names (lowercase, strip whitespace)
    df.columns = [str(col).strip().lower().replace(" ", "_") for col in df.columns]

    # ── Map columns fuzzily ───────────────────────────────────────────────────
    df = _map_columns(df)

    # ── 2. Validate required columns ──────────────────────────────────────────
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns (could not auto-detect): {', '.join(missing)}")

    # ── 3. Clean & engineer features ─────────────────────────────────────────
    df = _clean_dataframe(df)

    # ── 4. Build metadata ────────────────────────────────────────────────────
    meta = {
        "dataset_id": str(uuid.uuid4()),
        "filename": filename,
        "rows": len(df),
        "columns": len(df.columns),
        "uploaded_at": datetime.utcnow(),
        "size_kb": round(len(file_bytes) / 1024, 2),
        "column_names": list(df.columns),
    }

    return df, meta


def _clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """
    Apply all cleaning and feature engineering steps.

    Steps:
        1. Drop fully duplicate rows
        2. Parse and clean the date column
        3. Coerce numeric columns
        4. Fill missing optional columns with sensible defaults
        5. Derive revenue, profit, month & year columns
    """
    # ── Drop duplicates ───────────────────────────────────────────────────────
    df = df.drop_duplicates()

    # ── Parse dates ───────────────────────────────────────────────────────────
    df["date"] = pd.to_datetime(df["date"], infer_datetime_format=True, errors="coerce")
    df = df.dropna(subset=["date"])   # Remove rows with unparseable dates

    # ── Inject defaults for missing structural columns ────────────────────────
    if "product_name" not in df.columns:
        df["product_name"] = df.get("category", "Generic Item")
    if "quantity" not in df.columns:
        df["quantity"] = 1
    if "unit_price" not in df.columns:
        df["unit_price"] = 100.0
    if "region" not in df.columns:
        df["region"] = "Unknown"
    if "customer_name" not in df.columns:
        df["customer_name"] = "Guest"

    # ── Coerce numerics ───────────────────────────────────────────────────────
    for col in ["quantity", "unit_price"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["quantity", "unit_price"])
    df["quantity"] = df["quantity"].astype(int)
    df["unit_price"] = df["unit_price"].round(4)

    # ── Optional columns with defaults ────────────────────────────────────────
    if "discount" not in df.columns:
        df["discount"] = 0.0
    else:
        df["discount"] = pd.to_numeric(df["discount"], errors="coerce").fillna(0.0)
        df["discount"] = df["discount"].clip(0, 1)   # Ensure discount is 0–100%

    if "cost_price" not in df.columns:
        df["cost_price"] = df["unit_price"] * 0.6    # Assume 40% margin if unknown
    else:
        df["cost_price"] = pd.to_numeric(df["cost_price"], errors="coerce")
        df["cost_price"] = df["cost_price"].fillna(df["unit_price"] * 0.6)

    if "category" not in df.columns:
        df["category"] = "General"
    else:
        df["category"] = df["category"].fillna("General").str.strip()

    if "customer_segment" not in df.columns:
        df["customer_segment"] = "Consumer"
    else:
        df["customer_segment"] = df["customer_segment"].fillna("Consumer").str.strip()

    # ── Derived columns ───────────────────────────────────────────────────────
    # Revenue = quantity × unit_price × (1 - discount)
    df["revenue"] = (df["quantity"] * df["unit_price"] * (1 - df["discount"])).round(2)

    # Profit = Revenue - (quantity × cost_price)
    df["profit"] = (df["revenue"] - df["quantity"] * df["cost_price"]).round(2)

    # Time dimensions
    df["month"] = df["date"].dt.to_period("M").astype(str)   # e.g. "2024-01"
    df["year"] = df["date"].dt.year
    df["month_label"] = df["date"].dt.strftime("%b %Y")       # e.g. "Jan 2024"
    df["day_of_week"] = df["date"].dt.day_name()

    # Normalise string columns
    df["region"] = df["region"].str.strip().str.title()
    df["product_name"] = df["product_name"].str.strip()
    df["customer_name"] = df["customer_name"].str.strip()

    return df.reset_index(drop=True)


def dataframe_to_records(df: pd.DataFrame) -> list:
    """Convert DataFrame to a list of JSON-serialisable dicts for MongoDB."""
    records = df.copy()

    # Convert Period / Timestamp types that MongoDB cannot serialise
    for col in records.select_dtypes(include=["datetime64[ns]"]).columns:
        records[col] = records[col].dt.strftime("%Y-%m-%d")

    # Replace NaN / Inf with None (JSON null)
    records = records.replace({np.nan: None, np.inf: None, -np.inf: None})

    return records.to_dict(orient="records")
