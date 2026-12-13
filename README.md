<div align="center">

![Starbucks Sales Dashboard — Power BI, January to June 2023](assets/banner.svg)

[![Live on Vercel](https://img.shields.io/badge/Live_on-Vercel-101010?style=for-the-badge&logo=vercel)](https://starbucks-sales-amjad.vercel.app)
[![Power BI](https://img.shields.io/badge/Power_BI-Report-F2C811?style=for-the-badge)](Starbucks%20-%20Power%20BI/startbucks.pbix)
[![CSV](https://img.shields.io/badge/CSV-Dataset-00754A?style=for-the-badge)](Starbucks%20-%20Power%20BI/Dataset/Starbucks)

**₹58.87 million in sales across 214,470 units sold**

[Explore the dashboard](https://starbucks-sales-amjad.vercel.app) · [View the Power BI report](Starbucks%20-%20Power%20BI/startbucks.pbix)

</div>

## Sales overview

Compare sales at **Connaught Circle, IGI Airport and Paschim Vihar** from January through June 2023. Filter the web dashboard by month and location to see which product categories and weekdays generated the most revenue.

## Power BI preview

![Power BI report showing sales by hour, weekday, category, product type and size](public/report.png)

## Data and credits

The web dashboard uses the Orders and Products CSV files. [The calculation script](aggregate.py) multiplies each quantity by the first listed price for its product ID because some IDs have multiple prices. The totals match the rounded figures in the report.

Created during the **WS Cube Data Analytics Masterclass** with guidance from Ayushi Jain.
