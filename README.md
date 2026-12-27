# Sales Insights and Trend Analysis

This independent case study uses synthetic data. Results illustrate analytical methods and do not represent verified business outcomes.


[Dashboard](Sales.html) · [Excel model](Sales.xlsx) · [SQL](Sales.sql) · [DAX](Sales.dax) · [Monthly data](Sales.csv)

AtliQ Hardware scenario, January to December 2025. The query groups 7,680 orders before joining inventory on month, region and category. Grouping first prevents the inventory count from repeating for every order. Net revenue subtracts discounts and post-discount refunds from gross sales. Demand includes shipped and unfilled units.

- West left 563 of 10,129 requested units unfilled (5.56%). Filter to West and compare Storage with the other categories before reallocating stock.
- East recorded INR 6.17 million in discounts. Compare margins and conversion rates before tightening discount rules. The dataset lacks costs and cannot determine profit.
- Fourth-quarter net revenue was INR 45,148,886. A 7% growth scenario implies INR 48,309,308 next quarter. This is a planning target.

In MySQL Workbench, import Orders.csv and Inventory.csv into tables named Orders and Inventory. Keep Month as text and measures as integers. Use a unique inventory key on (Month, Region, Category) and index the same columns on Orders. Run Sales.sql in MySQL 8. The build checks the query with SQLite against all 192 expected groups.

## Explore the dashboard

Download the ZIP from the Code menu, extract it and open Sales.html in a browser. Use the filters to change the selection and choose a metric to update both charts. In Sales.xlsx, filter Records to change the visible total on Overview. The monthly chart retains the full series.

## Power BI setup

Import Sales.csv as Sales. Keep Month and categorical dimensions as text. Set numeric measures to whole numbers. Create each measure separately from Sales.dax. Format ratios as percentages and monetary values as INR. Compare cards with the Excel overview. This project supplies calculation source and an offline HTML dashboard. No PBIX is included. Power BI Desktop execution remains unverified.

| Page | Slicers | Trend | Comparison |
|---|---|---|---|
| Sales | Month, Region, Category | Net revenue by Month | Unfilled rate by Category |

## Rebuild and test


Python 3.12 and Node.js 20 or newer. Run from the extracted directory. The builder reads the included source CSV files and regenerates the analysis table, workbook, DAX and dashboard.

```sh
python -m pip install -r requirements.txt
python build.py
python verify.py
node test.js
```

