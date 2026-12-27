WITH rollup AS (
 SELECT Month, Region, Category, SUM(Gross-Discount-Refund) AS Net,
 SUM(Discount) AS Discounts, SUM(Refund) AS Refunds, SUM(Units) AS Shipped
 FROM Orders GROUP BY Month, Region, Category
)
SELECT r.Month,r.Region,r.Category,r.Net,r.Discounts,r.Refunds,i.Unfilled,
 r.Shipped+i.Unfilled AS Demand
FROM rollup r JOIN Inventory i
 ON i.Month=r.Month AND i.Region=r.Region AND i.Category=r.Category
ORDER BY r.Month,r.Region,r.Category;
