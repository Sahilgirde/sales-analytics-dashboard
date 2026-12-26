# Software Requirements Specification (SRS)

## 1. Introduction
### 1.1 Purpose
The purpose of this document is to present a detailed description of the Sales Analytics Dashboard. It will explain the purpose and features of the system, the interfaces of the system, what the system will do, the constraints under which it must operate, and how the system will react to external stimuli.

### 1.2 Scope
The Sales Analytics Dashboard is a web-based application designed to ingest raw sales datasets (CSV), clean and preprocess the data automatically, and generate an interactive dashboard of key performance indicators (KPIs) and visualizations. It is built using React on the frontend and FastAPI on the backend.

## 2. Overall Description
### 2.1 Product Perspective
This system is a standalone, self-contained web application. It operates using a client-server architecture where the frontend (React) communicates with the backend (FastAPI) via RESTful APIs. It utilizes SQLite as a relational datastore for persisting processed datasets and metadata.

### 2.2 User Classes and Characteristics
- **Business Analyst / Sales Manager**: The primary user who uploads CSV data to derive insights. They require an intuitive interface and fast, responsive charts.
- **System Administrator**: Responsible for deployment and maintenance (e.g., using Docker and CI/CD pipelines).

### 2.3 Operating Environment
- **Server**: Linux/Windows with Docker support.
- **Database**: SQLite 3.
- **Client**: Any modern web browser (Chrome, Firefox, Safari).

## 3. System Features
### 3.1 Data Ingestion and Processing
- **Description**: The system must accept CSV file uploads and dynamically map columns.
- **Requirement**: The backend must process files up to 50MB, handle missing values, and use Fuzzy Column Mapping to standardize schema fields (date, currency formats) using Pandas.

### 3.2 Interactive Visualization Dashboard
- **Description**: The system must display data via interactive charts (Line, Bar, Donut, Pie).
- **Requirement**: The frontend must update these charts dynamically based on global filters (Region, Category, Date).

### 3.3 Automated Report Generation
- **Description**: The user can download a summary report.
- **Requirement**: The backend must generate a PDF report containing KPIs and summary tables using ReportLab.

### 3.4 Machine Learning and Predictive Analytics
- **Description**: The system must provide intelligent insights beyond simple aggregations.
- **Requirement**: The backend must include inference endpoints for Time-Series Forecasting (ARIMA/Prophet), Anomaly Detection (Isolation Forest), Market Basket Analysis (Apriori), and Customer Segmentation.

## 4. Non-Functional Requirements
### 4.1 Performance Requirements
- The dashboard must load and render charts within 2 seconds for datasets up to 100,000 rows.
- API response times for filtered queries should be under 500ms.

### 4.2 Security Requirements
- All API endpoints must be secured using JSON Web Token (JWT) Authentication.
- Input validation on all API endpoints using Pydantic schemas.
- Uploaded CSV files must be parsed securely to prevent CSV injection or path traversal attacks.

### 4.3 Reliability & Availability
- The system should handle errors gracefully and provide meaningful error messages to the frontend.
- The use of Docker ensures environmental consistency, reducing deployment failures.

## 5. Other Requirements
### 5.1 Technology Stack
- **Frontend**: React 18, TailwindCSS, Chart.js
- **Backend**: FastAPI (Python 3.11), Pandas, Scikit-Learn, SQLite3
- **DevOps**: Docker, Docker Compose, GitHub Actions
