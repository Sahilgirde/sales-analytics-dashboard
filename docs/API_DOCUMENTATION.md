# 📡 Sales Analytics Dashboard — API Documentation

## Base URL
```
http://localhost:8000/api/v1
```

Interactive Swagger UI: `http://localhost:8000/docs`

---

## Authentication
**JWT (JSON Web Token)** authentication is now required for all API endpoints.

To authenticate:
1. Obtain a token via `POST /api/v1/token` with valid credentials.
2. Include the token in the `Authorization` header of all requests:
   `Authorization: Bearer <your_token_here>`

---

## Endpoints Reference

---

### `POST /upload-dataset`
Upload a CSV sales dataset for analysis.

**Content-Type:** `multipart/form-data`

**Form field:**
| Field | Type | Required | Description |
|---|---|---|---|
| `file` | File | ✅ | CSV file to upload |

**Success Response — 200**
```json
{
  "success": true,
  "message": "Dataset uploaded successfully. 108 rows processed.",
  "dataset_id": "3f9a2b1c-...",
  "meta": {
    "filename": "sales.csv",
    "rows": 108,
    "columns": 11,
    "size_kb": 7.4,
    "column_names": ["order_id", "date", "product_name", ...]
  }
}
```

**Error Responses**
| Status | Reason |
|---|---|
| 400 | File is not a CSV |
| 400 | File is empty |
| 422 | Missing required columns |

---

### `GET /total-revenue`
Return all KPI metrics for the dataset (optionally filtered).

**Query Parameters:**
| Param | Type | Required | Description |
|---|---|---|---|
| `dataset_id` | string | ✅ | ID from upload response |
| `region` | string | ❌ | Filter to specific region |
| `category` | string | ❌ | Filter to product category |
| `start_date` | string | ❌ | Start date `YYYY-MM-DD` |
| `end_date` | string | ❌ | End date `YYYY-MM-DD` |

**Response:**
```json
{
  "success": true,
  "data": {
    "total_revenue": 182450.50,
    "total_profit": 68234.30,
    "total_orders": 108,
    "total_customers": 100,
    "avg_order_value": 1689.35,
    "profit_margin": 37.40,
    "revenue_growth": 12.50
  }
}
```

---

### `GET /top-products`
Return top N products ranked by total revenue.

**Query Parameters:**
| Param | Type | Default | Description |
|---|---|---|---|
| `dataset_id` | string | — | Required |
| `top_n` | integer | 10 | Number of products (1–50) |
| `region` | string | — | Optional filter |
| `category` | string | — | Optional filter |
| `start_date` | string | — | Optional filter |
| `end_date` | string | — | Optional filter |

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "product_name": "Laptop Pro 15",
      "total_revenue": 58499.55,
      "total_quantity": 43,
      "total_profit": 18199.55,
      "avg_discount": 5.8
    }
  ]
}
```

---

### `GET /monthly-sales`
Return monthly revenue, profit, orders, and MoM growth.

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "month": "2024-01",
      "month_label": "Jan 2024",
      "revenue": 12450.20,
      "profit": 4890.10,
      "orders": 8,
      "growth_pct": null
    },
    {
      "month": "2024-02",
      "month_label": "Feb 2024",
      "revenue": 14203.80,
      "profit": 5321.40,
      "orders": 10,
      "growth_pct": 14.10
    }
  ]
}
```

---

### `GET /region-sales`
Return revenue, profit, and orders broken down by region.

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "region": "North",
      "total_revenue": 52340.00,
      "total_orders": 30,
      "total_profit": 19231.00,
      "revenue_pct": 28.68
    }
  ]
}
```

---

### `GET /customer-insights`
Return customer segment breakdown and top 10 customers.

**Response:**
```json
{
  "success": true,
  "data": {
    "segments": [
      {
        "segment": "Corporate",
        "total_revenue": 110230.50,
        "order_count": 52,
        "avg_order_value": 2119.82
      }
    ],
    "top_customers": [
      {
        "customer_name": "Alice Johnson",
        "total_revenue": 3899.97,
        "orders": 2
      }
    ]
  }
}
```

---

### `GET /category-breakdown`
Return revenue, profit, and margin by product category.

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "category": "Electronics",
      "total_revenue": 148230.40,
      "total_profit": 55840.20,
      "order_count": 72,
      "profit_margin": 37.67
    }
  ]
}
```

---

### `GET /growth-trends`
Return weekly and quarterly growth aggregations.

**Response:**
```json
{
  "success": true,
  "data": {
    "weekly": [...],
    "quarterly": [
      {
        "quarter": "2024Q1",
        "revenue": 42300.10,
        "profit": 15890.40,
        "growth_pct": null
      }
    ]
  }
}
```

---

### `GET /filter-options`
Return available values for all filter dropdowns.

**Response:**
```json
{
  "success": true,
  "data": {
    "regions": ["East", "North", "South", "West"],
    "categories": ["Electronics", "Furniture", "Stationery"],
    "date_range": {
      "min": "2024-01-05",
      "max": "2024-12-31"
    }
  }
}
```

---

### `GET /download-report`
Generate and stream a PDF analytics report.

**Query Parameters:** Same as `/total-revenue`

**Response:** Binary PDF stream
```
Content-Type: application/pdf
Content-Disposition: attachment; filename="sales_report_3f9a2b1c.pdf"
```

---

### `GET /datasets`
List recently uploaded datasets (most recent first, limit 20).

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "dataset_id": "3f9a2b1c-...",
      "filename": "sales.csv",
      "rows": 108,
      "columns": 11,
      "uploaded_at": "2024-03-06T10:30:00",
      "size_kb": 7.4
    }
  ]
}
```

---

### `GET /forecast`
Generate predictive sales forecasts using ARIMA or Prophet.

**Query Parameters:**
| Param | Type | Required | Description |
|---|---|---|---|
| `dataset_id` | string | ✅ | Dataset ID |
| `periods` | integer | ❌ | Number of days/months to forecast (default 30) |

**Response:**
```json
{
  "success": true,
  "data": [
    {"date": "2024-04-01", "predicted_revenue": 14500.20, "lower_bound": 13000, "upper_bound": 16000}
  ]
}
```

---

### `GET /anomalies`
Detect sales anomalies and outliers using Isolation Forest or Z-Score.

**Query Parameters:** Same as `/total-revenue`

**Response:**
```json
{
  "success": true,
  "data": [
    {"date": "2024-02-14", "revenue": 45000, "is_anomaly": true, "reason": "Revenue 3x standard deviation"}
  ]
}
```

---

### `GET /market-basket`
Identify frequently co-purchased items using the Apriori algorithm.

**Query Parameters:** Same as `/total-revenue`

**Response:**
```json
{
  "success": true,
  "data": [
    {"item_A": "Bread", "item_B": "Butter", "confidence": 0.85, "lift": 2.1}
  ]
}
```

---

## Error Format
All errors follow this structure:
```json
{
  "detail": "Human-readable error message"
}
```

## Status Codes
| Code | Meaning |
|---|---|
| 200 | Success |
| 400 | Bad request (invalid file type, empty file) |
| 404 | Dataset not found |
| 422 | Validation error (missing columns, invalid data) |
| 500 | Internal server error |
