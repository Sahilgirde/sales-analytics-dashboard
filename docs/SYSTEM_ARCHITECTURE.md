# System Architecture

This document contains Mermaid diagrams illustrating the robust, AI-ready architecture of the Sales Analytics Dashboard.

## 1. High-Level Component Architecture

```mermaid
graph TD
    Client[Web Browser / Client]
    
    subgraph Frontend [Frontend Container - React]
        UI[UI Components]
        Charts[Chart.js Visualizations]
        APIClient[Axios API Client]
    end
    
    subgraph Backend [Backend Container - FastAPI]
        Router[API Routers]
        Auth[JWT Auth Service]
        PandasEngine[Pandas Analytics Engine]
        MLEngine[Machine Learning Inference Engine]
        ReportGen[ReportLab PDF Generator]
    end
    
    subgraph Database [Database Layer]
        SQLite[(SQLite Relational DB)]
    end

    Client -->|HTTP / UI Interaction| Frontend
    UI --> Charts
    UI --> APIClient
    
    APIClient -->|REST API Calls| Router
    Router --> Auth
    Router --> PandasEngine
    Router --> MLEngine
    Router --> ReportGen
    
    PandasEngine <-->|Read/Write Datasets| SQLite
    Auth <-->|Verify Sessions| SQLite
```

## 2. Data Flow Diagram (DFD) - File Upload & Fuzzy Mapping

```mermaid
sequenceDiagram
    actor User
    participant React UI
    participant FastAPI Backend
    participant Pandas
    participant SQLite
    
    User->>React UI: Uploads CSV File
    React UI->>FastAPI Backend: POST /api/v1/upload-dataset
    FastAPI Backend->>FastAPI Backend: Fuzzy Column Mapping
    FastAPI Backend->>Pandas: Read CSV into DataFrame
    Pandas-->>FastAPI Backend: Standardized DataFrame
    FastAPI Backend->>FastAPI Backend: Clean Data (Impute nulls, format dates)
    FastAPI Backend->>SQLite: Store Processed Data & Metadata
    SQLite-->>FastAPI Backend: Return Dataset ID
    FastAPI Backend-->>React UI: Success Response (Dataset ID, Metadata)
    React UI-->>User: Show Dashboard UI
```

## 3. Analytics Request Flow

```mermaid
sequenceDiagram
    actor User
    participant React UI
    participant FastAPI Backend
    participant Pandas Engine

    User->>React UI: Selects Filter (e.g., Region="North")
    React UI->>FastAPI Backend: GET /api/v1/total-revenue?region=North&dataset_id=...
    FastAPI Backend->>FastAPI Backend: Verify JWT Token
    FastAPI Backend->>Pandas Engine: Load Cached DataFrame
    Pandas Engine->>Pandas Engine: Apply Filter (Region == 'North')
    Pandas Engine->>Pandas Engine: Perform Aggregation / Groupby
    Pandas Engine-->>FastAPI Backend: Aggregated Results (JSON)
    FastAPI Backend-->>React UI: Formatted Response
    React UI->>React UI: Re-render Charts
    React UI-->>User: Display Updated Dashboard
```

## 4. Machine Learning Request Flow

```mermaid
sequenceDiagram
    actor User
    participant React UI
    participant FastAPI Backend
    participant ML Engine
    
    User->>React UI: Requests Predictive Forecast
    React UI->>FastAPI Backend: GET /api/v1/forecast?periods=30
    FastAPI Backend->>FastAPI Backend: Verify JWT Token
    FastAPI Backend->>ML Engine: Trigger Forecasting Service
    ML Engine->>ML Engine: Load Time-Series Data from SQLite
    ML Engine->>ML Engine: Fit ARIMA/Prophet Model
    ML Engine->>ML Engine: Generate Forecast & Confidence Intervals
    ML Engine-->>FastAPI Backend: Prediction Results JSON
    FastAPI Backend-->>React UI: Forecast Payload
    React UI->>React UI: Render Forecast Line Chart
    React UI-->>User: Display Future Sales Trends
```
