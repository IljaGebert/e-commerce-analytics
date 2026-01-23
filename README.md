# E-Commerce Analytics Project – Olist Dataset

## Overview

This project analyzes the Brazilian Olist e-commerce dataset with the goal of extracting **business-relevant insights** about platform performance, seller behavior, and operational drivers.

The focus is not only on metrics, but on **decision-oriented analytics**:
What drives performance? Where are inefficiencies? Which sellers matter most?

The project is structured as a series of analytical modules, each answering a specific business objective, and visualized in **Power BI dashboards**.

---

## Tech Stack

- **SQL (SQLite)** – data modeling & analytical queries  
- **Python (pandas, NumPy, Jupyter Notebooks)** – documentation, validation, logic explanation  
- **Power BI** – interactive dashboards  
- **GitHub** – versioning & portfolio presentation  

---

## Dataset

Public Olist E-Commerce Dataset:
- Orders
- Sellers
- Customers
- Reviews
- Order Items
- Delivery Timestamps

Core fact tables:
- `fact_orders_agg`
- `fact_order_items`

Dimensions:
- Sellers
- Customers
- Time

---

## Analysis Modules

---

### 1️⃣ KPI Performance Overview

**Objective:**  
Create a high-level performance baseline of the marketplace.

**KPIs:**
- Gross Merchandise Value (GMV)
- Number of Orders
- Average Order Value (AOV)
- Average Delivery Time

**Visuals:**
- KPI cards
- GMV & AOV trends over time
- Delivery time trend
 
![KPI Overview](images/kpi_overview.png)

---

### 2️⃣ Operational Performance Drivers

This module focuses on **what drives operational quality and customer experience**.

---

#### 2.1 Seller Delivery Performance

**Question:**  
Which sellers are operational bottlenecks?

**Metrics:**
- Avg. delivery days per seller
- Order volume
- GMV

**Insights:**
- Identifies slow vs. fast sellers
- Highlights high-impact sellers

---

#### 2.2 Delivery Time vs Review Scores

**Question:**  
Does faster delivery actually improve customer satisfaction?

**Visualization:**
- Scatter plot
- Quadrant logic
- Seller-level granularity

**Segments:**
- Star Sellers
- Risk Sellers
- Hidden Gems
- Low Impact Sellers

![Delivery vs Reviews](images/delivery_vs_reviews.png)

---

#### 2.3 Volume vs Quality

**Question:**  
Are the most important sellers also the best performing?

**Logic:**
- Order volume vs review score
- GMV as size indicator
- Strategic positioning

---

### 3️⃣ Seller Performance Over Time

**Objective:**  
Understand seller stability, seasonality, and growth patterns.

**Metrics (monthly):**
- Orders
- GMV
- AOV
- Delivery Days

![Seller Over Time](images/seller_over_time.png)

---

### 4️⃣ Strategic Seller Segmentation

**Objective:**  
Classify sellers into strategic groups for business decisions.

**Segmentation logic:**
- GMV (impact)
- Review Score (quality)
- Order volume
- Activity duration

**Final segments:**
- ⭐ Star Sellers
- ⚠️ Risk Sellers
- 💎 Hidden Gems
- 📉 Low Impact Sellers

**Visualization:**
- Scatter plot with quadrant logic
- Color-coded segments
- Tooltip metrics

This enables:
- Account management prioritization
- Risk monitoring
- Growth opportunities
  
![Seller Segmentation](images/seller_segmentation.png)

---

## Key Insights & Business Recommendations

- Overall: 99K orders, $13.59M GMV, AOV $137, Avg. Delivery 12 days across ~3,100 sellers.
- Growth phase 2017–2018 with tripling of orders and GMV, followed by stabilization from mid-2018 onwards.
- Strong dependence on top sellers: Star Sellers and High Performers dominate GMV contribution.
- Logistics as a critical factor: Delays >12 days lead to significantly lower review scores (clear trend visible in scatter plot)
→ Potential: Reducing average delivery time by 2–3 days could noticeably improve customer satisfaction.

---

## How to Run

1. Clone repository
2. Open `olist.db`
3. Run SQL files in `/sql`
4. Open notebooks in `/notebooks`
5. Open Power BI file

---






