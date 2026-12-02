-- 1581. Customer Who Visited but Did Not Make Any Transactions · Easy · 02-joins · MySQL
-- https://leetcode.com/problems/customer-who-visited-but-did-not-make-any-transactions/
-- Task: Count how many times each customer visited the mall without making any transaction.
-- Idea: LEFT JOIN Visits to Transactions on visit_id, keep unmatched visits via WHERE t.transaction_id IS NULL (anti-join), then count per customer_id.
-- Gotchas: Must filter t.transaction_id IS NULL in WHERE (not ON) and count v.visit_id or * (COUNT(t.transaction_id) would be 0); NOT EXISTS is an equivalent anti-join.

SELECT v.customer_id, COUNT(v.visit_id) AS count_no_trans
FROM Visits AS v
LEFT JOIN Transactions AS t
  ON v.visit_id = t.visit_id
WHERE t.transaction_id IS NULL
GROUP BY v.customer_id;
