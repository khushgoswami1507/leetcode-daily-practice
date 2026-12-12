-- LeetCode 1581 - Customers Who Visited but Did Not Make Any Transactions
SELECT customer_id,
       COUNT(transaction_id) AS count_no_trans
FROM Transactions t
RIGHT JOIN Visits v
    ON t.visit_id = v.visit_id
WHERE t.transaction_id IS NULL
GROUP BY customer_id;