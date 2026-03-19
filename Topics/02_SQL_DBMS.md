# SQL & DBMS – Interview Guide (50+ Q&A)

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| INNER vs LEFT JOIN | INNER = matches only; LEFT = all left + matches |
| WHERE vs HAVING | WHERE before aggregation; HAVING after |
| Window vs GROUP BY | Window keeps all rows; GROUP BY reduces |
| ACID | Atomicity, Consistency, Isolation, Durability |

---

## Top 55 Interview Q&A – SQL & DBMS

Q1: What is the difference between INNER JOIN and LEFT JOIN?
> "INNER JOIN returns only rows that have a match in both tables. LEFT JOIN returns all rows from the left table and matching rows from the right; if no match, right columns are NULL. Use LEFT when you want to keep all left rows even without a match."

Q2: When would you use a LEFT JOIN instead of INNER?
> "When you need to preserve all rows from the left table. Example: all customers and their orders—INNER would drop customers with no orders. LEFT gives you customers with NULL for order columns when they have none."

Q3: Explain RIGHT JOIN and FULL OUTER JOIN.
> "RIGHT JOIN keeps all right rows, matching left or NULL. FULL OUTER keeps all from both—union of LEFT and RIGHT. Rarely used; often restructure with LEFT. FULL OUTER for finding rows that don't match in either direction."

Q4: What is a CROSS JOIN?
> "Cartesian product—every row of A with every row of B. N rows in A, M in B → N×M rows. Use for combinations (e.g. all product×store). Can be expensive; use with caution."

Q5: What is the difference between WHERE and HAVING?
> "WHERE filters rows before aggregation. HAVING filters after GROUP BY. You can't use aggregate functions in WHERE (e.g. WHERE COUNT(*)>5 is invalid); use HAVING. WHERE first reduces the dataset; HAVING filters grouped results."

Q6: Can you use ORDER BY with aggregate functions?
> "ORDER BY can reference aliases: SELECT customer_id, SUM(amount) AS total FROM orders GROUP BY customer_id ORDER BY total DESC. Some DBs allow ORDER BY aggregate directly. ORDER BY runs after SELECT."

Q7: What is the difference between ROW_NUMBER, RANK, and DENSE_RANK?
> "ROW_NUMBER: unique per row, no ties. RANK: same rank for ties, gaps after (1,2,2,4). DENSE_RANK: same rank for ties, no gaps (1,2,2,3). Use ROW_NUMBER for unique ordering, RANK when ties matter but gaps OK, DENSE_RANK when gaps don't make sense."

Q8: What is PARTITION BY in a window function?
> "Splits the result set into partitions; the window function runs independently per partition. Like GROUP BY but keeps all rows. Example: SUM(amount) OVER (PARTITION BY customer_id) gives per-customer total on each row."

Q9: What is ORDER BY inside OVER()?
> "Defines the ordering within the window. For running totals: ORDER BY date. For ROW_NUMBER: defines tie-breaking. Without PARTITION BY, ORDER BY makes it a cumulative window. RANGE vs ROWS affects frame boundaries."

Q10: What is a correlated subquery?
> "A subquery that references the outer query. Runs once per row of the outer query. Example: SELECT * FROM orders o WHERE amount > (SELECT AVG(amount) FROM orders WHERE customer_id = o.customer_id). Can be slow; consider JOIN or window function."

Q11: When would you use a CTE instead of a subquery?
> "CTEs are more readable, reusable (can reference same CTE multiple times), and support recursion. Use for complex logic, readability, or recursive queries (e.g. org hierarchy). Subqueries are fine for simple cases."

Q12: What is a recursive CTE?
> "A CTE that references itself. Needs anchor (base case) and recursive member. Example: WITH RECURSIVE tree AS (SELECT * FROM nodes WHERE parent IS NULL UNION ALL SELECT n.* FROM nodes n JOIN tree t ON n.parent=t.id) SELECT * FROM tree. Used for hierarchies."

Q13: What is the N+1 query problem?
> "One query fetches a list; then N queries in a loop to fetch related data. Fix: JOIN or use IN with a subquery to batch. ORMs can cause this with lazy loading—use eager loading or explicit JOINs."

Q14: How do you find duplicate rows?
> "GROUP BY the columns that should be unique, HAVING COUNT(*)>1. Or use window: SELECT * FROM (SELECT *, ROW_NUMBER() OVER (PARTITION BY col1,col2 ORDER BY id) rn FROM t) WHERE rn>1."

Q15: How do you delete duplicates keeping one row?
> "Use a subquery or CTE to identify rows to keep (e.g. MIN(id) per group), then DELETE WHERE id NOT IN (keepers). Or DELETE USING a self-join on duplicates. DB-specific syntax varies."

Q16: What is the difference between UNION and UNION ALL?
> "UNION removes duplicates; UNION ALL keeps all rows. UNION ALL is faster (no dedup). Use UNION when you need distinct rows; UNION ALL when you know there are no duplicates or you want to keep them."

Q17: What is an index and when do you create one?
> "An index speeds up lookup (WHERE, JOIN, ORDER BY). Create on columns used in filters and joins. Trade-off: faster reads, slower writes (INSERT/UPDATE/DELETE must update index). Don't over-index."

Q18: What is a composite index and column order?
> "Index on multiple columns. Order matters—leftmost prefix. Index (a, b, c) helps WHERE a=? and WHERE a=? AND b=? but not WHERE b=? alone. Put most selective column first."

Q19: What is a covering index?
> "An index that includes all columns needed by the query. Database can satisfy the query from the index alone (index-only scan). Avoids table lookup. Add INCLUDE columns in some DBs."

Q20: What is ACID?
> "Atomicity: all or nothing. Consistency: valid state before and after. Isolation: concurrent transactions don't see each other's uncommitted state. Durability: committed data survives crash. Ensures reliable transactions."

Q21: What are isolation levels?
> "Read Uncommitted, Read Committed, Repeatable Read, Serializable. Read Uncommitted: can see uncommitted data (dirty read). Read Committed: only committed. Repeatable Read: same query same result in transaction. Serializable: full isolation."

Q22: What is a dirty read?
> "Reading data that another transaction has modified but not committed. If that transaction rolls back, you read invalid data. Prevented by Read Committed or higher."

Q23: What is a phantom read?
> "Re-running a query in a transaction and getting new rows that appeared (inserted by another transaction). Prevented by Serializable or sometimes Repeatable Read with locking."

Q24: What is a deadlock?
> "Two transactions each wait for the other to release a lock. DB detects and aborts one (victim). Prevent: access tables in same order; keep transactions short; use appropriate isolation."

Q25: What is normalization?
> "Designing schema to reduce redundancy and anomalies. 1NF: atomic values, no repeating groups. 2NF: no partial dependency. 3NF: no transitive dependency. BCNF: every determinant is a candidate key."

Q26: What is 3NF?
> "Third normal form: 2NF + no transitive dependency. Non-key attribute shouldn't depend on another non-key. Example: if address depends on city and city depends on customer_id, move city to a separate table."

Q27: When would you denormalize?
> "When read performance matters more than write consistency. Add redundant columns or tables to avoid JOINs. Common in reporting, data warehouses. Trade-off: update anomalies, more storage."

Q28: What is a primary key vs unique key?
> "Primary key: unique, not null, one per table. Unique: unique, can have NULL (NULLs may be treated differently). Unique allows multiple rows with NULL in some DBs. Primary key often clustered."

Q29: What is a foreign key?
> "References primary key of another table. Enforces referential integrity—can't insert orphan. Cascading: ON DELETE CASCADE removes children when parent deleted. Use for data integrity."

Q30: How do you optimize a slow query?
> "Run EXPLAIN/EXPLAIN ANALYZE. Add indexes on filtered/joined columns. Avoid SELECT *; fetch only needed columns. Avoid functions on indexed columns in WHERE (e.g. WHERE UPPER(name)=... prevents index use). Limit result size. Consider partitioning."

Q31: What is EXPLAIN and EXPLAIN ANALYZE?
> "EXPLAIN shows query plan—how DB will execute. EXPLAIN ANALYZE runs the query and shows actual rows, time. Look for sequential scans on large tables, high cost. Use to find missing indexes or bad plans."

Q32: What is a sequential scan?
> "Reading every row of a table. Expensive for large tables. Index scan is preferred when selective. Sometimes sequential scan is correct (e.g. reading most of the table)."

Q33: What is a self-join and when use it?
> "Joining a table to itself. Use for hierarchical data (employee-manager), or comparing rows within the same table. Need aliases: FROM employees e1 JOIN employees e2 ON e1.manager_id = e2.id."

Q34: What is the difference between DELETE, TRUNCATE, and DROP?
> "DELETE: removes rows, can have WHERE, triggers fire, can rollback. TRUNCATE: removes all rows, faster, no row-by-row, resets identity. DROP: removes the table. Use TRUNCATE for full table clear; DELETE for conditional."

Q35: What is a view?
> "Virtual table—stored query. Simplifies complex queries; can add security (hide columns). Materialized view (some DBs): physically stores result, refreshed periodically. Regular view runs query each time."

Q36: What is a stored procedure?
> "Precompiled SQL stored in DB. Can have parameters, control flow, transactions. Reduces network round-trips. Trade-off: logic in DB, harder to version, vendor lock-in. Use for performance-critical batch logic."

Q37: What is a trigger?
> "Code that runs automatically on INSERT/UPDATE/DELETE. Before or after. Use for audit logs, derived columns, validation. Can make behavior hard to trace; use sparingly."

Q38: How do you paginate results?
> "LIMIT n OFFSET m. Or keyset/cursor: WHERE id > last_seen_id ORDER BY id LIMIT n—more efficient for large offsets. OFFSET is slow for large m (still scans skipped rows)."

Q39: What is the difference between IN and EXISTS?
> "IN: checks if value in subquery result. EXISTS: returns true if subquery returns any row. For correlated subqueries, EXISTS can be faster (short-circuits). IN can have issues with NULL. Optimizer may rewrite them similarly."

Q40: How do you find the nth highest value?
> "SELECT DISTINCT amount FROM orders ORDER BY amount DESC LIMIT 1 OFFSET n-1. Or use RANK() and filter. Or subquery: WHERE n-1 = (SELECT COUNT(DISTINCT amount) FROM orders o2 WHERE o2.amount > o1.amount)."

Q41: What is a transaction?
> "A unit of work—multiple statements execute atomically. BEGIN; ... COMMIT; or ROLLBACK. Ensures all or nothing. Use for operations that must be consistent together."

Q42: What is a lock?
> "Mechanism to control concurrent access. Row-level, page-level, table-level. Read lock vs write lock. Blocking: one transaction waits for another's lock. Deadlock: circular wait."

Q43: What is a B-tree index?
> "Balanced tree structure. Supports equality and range queries. Logarithmic lookup. Default index type in most DBs. Good for ORDER BY, range scans."

Q44: What is a hash index?
> "For equality only—no range. O(1) average lookup. Not all DBs support. Good for exact match on key. B-tree is more versatile."

Q45: What is connection pooling?
> "Reuses DB connections instead of opening new ones per request. Reduces connection overhead. Configure pool size. Libraries: SQLAlchemy, pgBouncer for Postgres."

Q46: What is the difference between CHAR and VARCHAR?
> "CHAR is fixed length; pads with spaces. VARCHAR is variable length. Use VARCHAR for most text. CHAR for fixed-length codes (e.g. ISO country). VARCHAR saves space for shorter values."

Q47: How do you handle NULL in comparisons?
> "NULL = NULL is not true; use IS NULL. NULL in aggregations: COUNT(*) counts rows; COUNT(col) excludes NULLs. Use COALESCE for defaults."

Q48: What is COALESCE?
> "Returns first non-NULL argument. COALESCE(a, b, c) — if a is NULL, try b, etc. Use for defaults: COALESCE(phone, 'N/A')."

Q49: What is CASE expression?
> "Conditional: CASE WHEN cond THEN val WHEN cond2 THEN val2 ELSE default END. Use in SELECT, WHERE, ORDER BY. For simple if-else on one column, CASE col WHEN 'a' THEN 1 END."

Q50: What is a subquery in the FROM clause?
> "Derived table: SELECT * FROM (SELECT ...) AS t. Must have alias. Use for staging, breaking complex logic. Can be replaced by CTE for readability."

Q51: How do you do an upsert (INSERT or UPDATE)?
> "INSERT ... ON CONFLICT DO UPDATE (PostgreSQL). MERGE (SQL Server, Oracle). INSERT IGNORE or INSERT ... ON DUPLICATE KEY UPDATE (MySQL). Syntax varies by DB."

Q52: What is a schema (database object)?
> "Namespace for tables, views. Organizes objects. In Postgres, schema is within database. public is default. Use for multi-tenant or logical separation."

Q53: What is the difference between COUNT(*) and COUNT(column)?
> "COUNT(*) counts all rows including NULLs. COUNT(column) counts non-NULL values in that column. Use COUNT(*) for total rows; COUNT(column) when you want to exclude NULLs."

Q54: How do you get distinct combinations?
> "SELECT DISTINCT col1, col2 FROM t. Or GROUP BY col1, col2 (if no aggregates, similar to DISTINCT)."

Q55: What is a clustered vs non-clustered index?
> "Clustered: data stored in index order; one per table (often primary key). Non-clustered: separate structure; points to data. Lookup goes: non-clustered → clustered/key. Term used in SQL Server; Postgres has different model."

---

## Key Talking Points

- JOINs: INNER vs LEFT; know when to keep all rows.
- Aggregation: WHERE before, HAVING after. Window functions keep rows.
- Indexes: WHERE, JOIN, ORDER BY; composite order; covering index.
- ACID, isolation levels, deadlocks.
- Normalization vs denormalization; EXPLAIN for optimization.
