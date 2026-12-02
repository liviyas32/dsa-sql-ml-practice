-- 1068. Product Sales Analysis I · Easy · 02-joins · MySQL
-- https://leetcode.com/problems/product-sales-analysis-i/
-- Task: Return product_name, year, and price for every sale in Sales.
-- Idea: Join Sales to Product on product_id to pull each sale's product_name.
-- Gotchas: Because product_id is a foreign key to Product, LEFT JOIN and INNER JOIN return identical results (INNER JOIN gives the optimizer more freedom).

SELECT p.product_name, s.year, s.price
FROM Sales AS s
LEFT JOIN Product AS p
  ON s.product_id = p.product_id;
