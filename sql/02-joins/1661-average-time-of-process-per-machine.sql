-- 1661. Average Time of Process per Machine · Easy · 02-joins · MySQL
-- https://leetcode.com/problems/average-time-of-process-per-machine/
-- Task: Compute each machine's average process duration (end - start) rounded to 3 decimal places.
-- Idea: Compare 4 patterns — self-join, single-scan CASE WHEN, production-safe CTE with HAVING, and LEAD() window function.
-- Gotchas: Direct CASE WHEN is fastest (1 scan) but breaks silently if a process has a 'start' with no 'end'; CTE + HAVING or LEAD() + IS NOT NULL handles incomplete pairs safely.

-- Approach 1: Self-JOIN (2 scans; automatically drops unpaired rows)
SELECT
    a.machine_id,
    ROUND(AVG(a.timestamp - b.timestamp), 3) AS processing_time
FROM Activity AS a
JOIN Activity AS b
  ON a.machine_id = b.machine_id
 AND a.process_id = b.process_id
WHERE a.activity_type = 'end'
  AND b.activity_type = 'start'
GROUP BY a.machine_id;

-- Approach 2: Direct CASE WHEN (1 scan; fastest when every start has a matching end)
SELECT
    machine_id,
    ROUND(
        SUM(CASE WHEN activity_type = 'end' THEN timestamp ELSE -timestamp END)
        / COUNT(DISTINCT process_id),
        3
    ) AS processing_time
FROM Activity
GROUP BY machine_id;

-- Approach 3: Production-safe per-process CTE (1 scan + guards against missing start/end)
WITH ProcessTimes AS (
    SELECT
        machine_id,
        process_id,
        MAX(CASE WHEN activity_type = 'end' THEN timestamp END)
          - MAX(CASE WHEN activity_type = 'start' THEN timestamp END) AS duration
    FROM Activity
    GROUP BY machine_id, process_id
    HAVING COUNT(DISTINCT activity_type) = 2
)
SELECT
    machine_id,
    ROUND(AVG(duration), 3) AS processing_time
FROM ProcessTimes
GROUP BY machine_id;
