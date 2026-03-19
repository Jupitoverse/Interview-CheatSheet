-- SQL – Interview-Ready Snippets

-- JOINs
SELECT o.id, c.name
FROM orders o
INNER JOIN customers c ON o.customer_id = c.id;

SELECT c.name FROM customers c
LEFT JOIN orders o ON c.id = o.customer_id
WHERE o.id IS NULL;

-- Aggregation
SELECT customer_id, COUNT(*), SUM(amount)
FROM orders
GROUP BY customer_id
HAVING COUNT(*) > 5;

-- Window
SELECT id, amount,
  SUM(amount) OVER (ORDER BY date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS rolling_sum,
  RANK() OVER (PARTITION BY customer_id ORDER BY amount DESC) AS rnk
FROM orders;

-- Index
CREATE INDEX idx_orders_customer ON orders(customer_id);
CREATE INDEX idx_orders_date ON orders(created_at);

-- Subquery
SELECT * FROM orders
WHERE amount > (SELECT AVG(amount) FROM orders);

-- CTE
WITH top_customers AS (
  SELECT customer_id FROM orders GROUP BY customer_id ORDER BY SUM(amount) DESC LIMIT 10
)
SELECT * FROM customers WHERE id IN (SELECT customer_id FROM top_customers);
