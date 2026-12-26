# Agile Sprint Tracking

This document simulates the Agile workflow used during the development of the internship project, demonstrating standard corporate project management practices.

## Sprint 1: Foundation & Setup (Weeks 1-2)
**Goal:** Project initialization, architecture design, and basic backend setup.

| Issue ID | Type | Task Description | Status | Assignee |
|---|---|---|---|---|
| SAD-001 | Task | Define System Architecture and SRS | Done | Intern |
| SAD-002 | Task | Initialize GitHub repository & folder structure | Done | Intern |
| SAD-003 | Task | Setup FastAPI backend skeleton and environment variables | Done | Intern |
| SAD-004 | Task | Setup React frontend with TailwindCSS | Done | Intern |
| SAD-005 | Feature | Create basic CSV upload endpoint (Backend) | Done | Intern |

## Sprint 2: Data Pipeline & Basic UI (Weeks 3-4)
**Goal:** Implement data cleaning via Pandas and build the basic frontend dashboard layout.

| Issue ID | Type | Task Description | Status | Assignee |
|---|---|---|---|---|
| SAD-006 | Feature | Implement Pandas data cleaning pipeline (nulls, types) | Done | Intern |
| SAD-007 | Feature | Setup MongoDB connection via Motor | Done | Intern |
| SAD-008 | Feature | Build React Drag-and-Drop file uploader component | Done | Intern |
| SAD-009 | Feature | Design Dashboard Layout (Sidebar, Topbar, KPI grid) | Done | Intern |

## Sprint 3: Analytics APIs & Data Visualization (Weeks 5-6)
**Goal:** Complete backend analytics logic and connect frontend charts.

| Issue ID | Type | Task Description | Status | Assignee |
|---|---|---|---|---|
| SAD-010 | Feature | Develop KPI endpoints (Revenue, Profit, Orders) | Done | Intern |
| SAD-011 | Feature | Develop Chart endpoints (Monthly trends, Top products) | Done | Intern |
| SAD-012 | Feature | Integrate Chart.js in React and bind to API data | Done | Intern |
| SAD-013 | Bug | Fix timezone parsing issue in Pandas datetime conversion | Done | Intern |

## Sprint 4: Advanced Features & Refinement (Weeks 7-8)
**Goal:** Add global filtering, PDF generation, and polish the UI.

| Issue ID | Type | Task Description | Status | Assignee |
|---|---|---|---|---|
| SAD-014 | Feature | Implement global state for Region/Category filters | Done | Intern |
| SAD-015 | Feature | Update backend APIs to accept and apply filter params | Done | Intern |
| SAD-016 | Feature | Implement ReportLab PDF generation endpoint | Done | Intern |
| SAD-017 | Task | UI Polish: Add loading spinners and error toasts | Done | Intern |

## Sprint 5: Production Readiness & Handoff (Weeks 9-10)
**Goal:** Dockerize the application, set up CI/CD, and finalize documentation.

| Issue ID | Type | Task Description | Status | Assignee |
|---|---|---|---|---|
| SAD-018 | DevOps | Write Dockerfiles for Backend and Frontend | Done | Intern |
| SAD-019 | DevOps | Create docker-compose.yml for unified environment | Done | Intern |
| SAD-020 | DevOps | Set up GitHub Actions CI pipeline for Pytest | Done | Intern |
| SAD-021 | Task | Write unit tests for analytics backend | Done | Intern |
| SAD-022 | Task | Compile Final Internship Project Report | Done | Intern |

## Sprint 6: Advanced Analytics & Machine Learning (Weeks 11-12)
**Goal:** Integrate predictive models and advanced data analytics features to elevate the project to an academic thesis level.

| Issue ID | Type | Task Description | Status | Assignee |
|---|---|---|---|---|
| SAD-023 | Feature | Implement Fuzzy Column Mapping for dynamic CSV ingestion | Done | Intern |
| SAD-024 | Feature | Add Predictive Sales Forecasting (ARIMA/Prophet) | Done | Intern |
| SAD-025 | Feature | Develop Customer Segmentation clustering models | Done | Intern |
| SAD-026 | Feature | Implement Anomaly Detection for identifying sales outliers | Done | Intern |
| SAD-027 | Feature | Build Market Basket Analysis for product associations | Done | Intern |

## Sprint 7: Security, Persistence & Data Strategy (Weeks 13-14)
**Goal:** Enhance application security, finalize the persistent database schema, and integrate rigorous test data.

| Issue ID | Type | Task Description | Status | Assignee |
|---|---|---|---|---|
| SAD-028 | DevOps | Migrate from MongoDB to SQLite for simpler, robust deployment | Done | Intern |
| SAD-029 | Security | Implement JWT Authentication and user sessions | Done | Intern |
| SAD-030 | Task | Source industry Indian datasets (Amazon, BigBasket, Blinkit, Zomato, Myntra) | Done | Intern |
| SAD-031 | Task | Finalize all System Architecture and API Documentation | Done | Intern |
