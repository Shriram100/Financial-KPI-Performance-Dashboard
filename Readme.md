Financial KPI Performance Dashboard
Project Overview

This project demonstrates an end-to-end business intelligence workflow using Power BI to analyze financial performance and track KPI achievements across regions, products, and time periods.

The dashboard helps decision-makers monitor business performance, identify revenue gaps, and evaluate target achievement.

This project simulates a real-world analytics use case used by finance and strategy teams.

Business Objectives

The dashboard answers key business questions:

• Are we meeting our revenue targets?
• Which regions contribute the most revenue?
• Which products drive the highest profit?
• Where do we have performance gaps?
• Which categories require strategic attention?

Project Workflow
Raw Data → Data Cleaning → Data Modeling → DAX Measures → Dashboard Visualization → Business Insights

Steps performed:

Data cleaning and transformation

Dimensional modeling (Star Schema)

DAX calculations for KPIs

Interactive dashboard creation

Business insight extraction

Data Model

The project follows a Star Schema design.

Fact Table

FactSales

Dimension Tables

DimDate
DimProduct
DimRegion
DimCustomer

This structure improves query performance and supports scalable analytics.

Key DAX Measures

Some important measures used in the dashboard:

Total Revenue = SUM(FactSales[Revenue])

Total Profit = SUM(FactSales[Profit])

Profit Margin =
DIVIDE([Total Profit],[Total Revenue])

Total Target =
SUM(TargetTable[Target Amount])

Achievement % =
DIVIDE([Total Revenue],[Total Target])

Target Gap =
[Total Revenue] - [Total Target]

These measures power the KPI monitoring visuals.

Dashboard Pages
1 Executive Overview

Provides a high-level summary of business performance.

Key visuals:

• Revenue KPI cards
• Monthly revenue trends
• Profit margin analysis
• Category performance

2 Regional Performance

Analyzes performance across regions.

Key visuals:

• Regional revenue distribution
• Sales by location
• Region-wise profit comparison

3 Product & Profitability Analysis

Focuses on product contribution and profitability.

Key visuals:

• Top selling products
• Profitability by category
• Product performance ranking

4 Target vs Performance

Evaluates business performance against targets.

Key visuals:

• Target vs actual revenue trend
• Target achievement percentage
• Regional performance gap
• Top and bottom performers

Key Business Insights

Example insights derived from the analysis:

• Revenue grew consistently across multiple quarters
• South region generated the highest revenue contribution
• Electronics category has high sales but lower profit margin
• Top 5 products contribute nearly 40% of total revenue

These insights help business leaders make data-driven strategic decisions.

Tools & Technologies Used

• Power BI
• DAX
• Excel
• Data Modeling
• Business Intelligence Techniques

Optional:

• Python (data generation / EDA)
• SQL (data storage)

Project Screenshots

Dashboard previews:

Page 1 – Executive Overview
Page 2 – Regional Performance
Page 3 – Product Analysis
Page 4 – Target vs Performance

(Screenshots available in the images folder)

How to Use

Download the .pbix file from the powerbi folder

Open in Power BI Desktop

Explore interactive dashboards and slicers

Author

ShriRam

Data Analyst | Business Intelligence Developer