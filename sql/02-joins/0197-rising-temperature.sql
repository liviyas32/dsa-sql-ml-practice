-- 0197. Rising Temperature · Easy · 02-joins · MySQL
-- https://leetcode.com/problems/rising-temperature/
-- Task: Return IDs of dates with a higher temperature than the previous calendar day.
-- Idea: Self-join Weather matching each day b to the previous day a via DATE_ADD(a.recordDate, INTERVAL 1 DAY), then filter b.temperature > a.temperature.
-- Gotchas: Never assume consecutive IDs mean consecutive dates (missing dates happen); DATE_ADD keeps b.recordDate indexable unlike DATEDIFF(), and plain date subtraction fails across month boundaries in MySQL.

SELECT b.id
FROM Weather AS a
JOIN Weather AS b
  ON b.recordDate = DATE_ADD(a.recordDate, INTERVAL 1 DAY)
WHERE b.temperature > a.temperature;
