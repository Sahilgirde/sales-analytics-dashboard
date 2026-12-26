# Final Year Academic Thesis & Project Report
**Sales Analytics Dashboard: An AI-Ready Full-Stack Analytics Platform**

## 1. Abstract
In the modern corporate landscape, data-driven decision-making is paramount. This thesis project involves the design, development, and deployment of a scalable, high-performance Sales Analytics Dashboard enriched with Machine Learning capabilities. The application automates data ingestion, cleaning, and advanced predictive modeling of tabular sales data. Built with React.js and FastAPI, the system provides real-time interactive charting, automated PDF report generation, and robust predictive insights (Forecasting, Anomaly Detection, Market Basket Analysis), demonstrating modern web architecture, data engineering pipelines, and applied artificial intelligence.

## 2. Introduction
### 2.1 Problem Statement
Sales teams often rely on static spreadsheet reports which are tedious to update and fail to uncover hidden patterns or predict future trends. There is a critical need for a dynamic, intelligent web-based tool that can take raw CSV exports, instantly transform them into an interactive analytical dashboard, and apply machine learning algorithms to generate actionable business intelligence.

### 2.2 Objectives
- Develop a responsive, interactive web frontend using React and TailwindCSS.
- Build a robust, asynchronous backend API using FastAPI and Pandas for complex data manipulation.
- Implement advanced Machine Learning models for Predictive Forecasting, Customer Segmentation, and Anomaly Detection.
- Ensure production-grade security and persistence using JWT Authentication and SQLite.
- Validate the system using high-fidelity industry Indian datasets (e.g., E-commerce, Quick Commerce, Grocery).

## 3. Literature Review & Technology Choice
- **React.js**: Chosen for its component-based architecture and extensive ecosystem, enabling highly interactive data visualizations via Chart.js.
- **FastAPI**: Selected for its high performance, native async support, and automatic OpenAPI documentation, which is ideal for data-heavy APIs and ML inference serving.
- **Pandas & Scikit-Learn**: The industry standards for tabular data manipulation and applied machine learning in Python, perfectly suited for cleaning, aggregating, and modeling CSV uploads.
- **SQLite**: Chosen over MongoDB for its lightweight, serverless nature, providing robust relational persistence without the operational overhead of a standalone database server.

## 4. System Design & Architecture
*(Refer to SYSTEM_ARCHITECTURE.md for detailed diagrams)*
The system follows a modern multi-tier architecture:
1. **Presentation Layer**: React SPA hosted on Nginx.
2. **Application Layer**: FastAPI application running on Uvicorn, secured by JWT Authentication.
3. **Intelligence Layer**: Pandas Analytics Engine and ML Inference Module for forecasting and clustering.
4. **Data Layer**: SQLite relational database for persistence of parsed metadata, user sessions, and dataset records.

## 5. Implementation Details
### 5.1 Data Pipeline & Fuzzy Mapping
The backend utilizes an intelligent pipeline approach for file uploads:
`Upload -> File Validation -> Fuzzy Column Mapping -> Pandas DataFrame Loading -> Cleaning (Null imputation, Type casting) -> SQLite storage.`
Fuzzy Column Mapping allows the system to intelligently map varying CSV column names to standardized schema fields, reducing the burden of manual data formatting.

### 5.2 Advanced Machine Learning Modules
The core differentiator of this project is its integration of intelligent algorithms:
- **Predictive Forecasting:** Time-series forecasting (e.g., ARIMA/Prophet) to predict future revenue and order volumes.
- **Anomaly Detection:** Statistical methods (Isolation Forest/Z-Score) to flag unusual sales spikes or dips, alerting management to potential fraud or unexpected market events.
- **Market Basket Analysis:** Apriori algorithm implementation to identify frequently co-purchased items, enabling strategic cross-selling.
- **Customer Segmentation:** Clustering algorithms to segment users based on purchasing behavior and Lifetime Value (LTV).

### 5.3 Security & DevOps
The application mandates JWT (JSON Web Token) authentication for all critical endpoints, ensuring data privacy. The project utilizes GitHub Actions for continuous integration, automatically running Pytest suites and Flake8 linting. Docker Compose orchestrates the microservices for seamless deployment.

## 6. Testing & Validation via Industry Datasets
To rigorously validate the system's analytical and machine learning capabilities, five high-fidelity industry datasets sourced from the Indian market were utilized:
1. **Amazon India Electronics** (E-commerce B2B/B2C)
2. **BigBasket Grocery** (Market Basket testing)
3. **Blinkit Quick Commerce** (Delivery optimization and anomaly detection)
4. **Zomato Food Delivery** (Geospatial and categorical sales)
5. **Myntra Fashion Retail** (Discount impact and return rate analysis)

Unit testing was implemented using `pytest`. The endpoints were validated against these datasets to ensure all aggregations and ML inferences returned mathematically correct and logically sound results.

## 7. Results & Output
The final application successfully processes datasets of up to 50MB in seconds. The interactive dashboard updates instantly based on filter criteria, the predictive models provide realistic forecasts with confidence intervals, and the PDF generation service produces accurate, professional summary documents.

## 8. Conclusion & Future Scope
The Sales Analytics Dashboard meets and exceeds all project and academic objectives, providing a scalable, intelligent template for enterprise-grade analytics platforms. 
**Future Enhancements:**
- Integration of Large Language Models (LLMs) to allow users to query the dashboard using natural language ("What was our top product last month?").
- Support for direct cloud database connections (e.g., Snowflake, AWS Redshift) to enable live-streaming data analysis.
