-- Write your query below
SELECT c.name
FROM customers AS c
LEFT JOIN orders As o 
    ON o.customer_id=c.id
where customer_id is NULL

