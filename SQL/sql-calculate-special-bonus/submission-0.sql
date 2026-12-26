-- Write your query below
--FIRST CHEKC THE CONDITION AND THEN IF SATISFIY THEN SALARY AS BONOUS OTHER WISE 0
SELECT 
    employee_id,
    CASE
        WHEN employee_id%2=1
        AND name NOT LIKE 'M%'
        THEN salary
        ELSE 0
    END as bonus
FROM employees
ORDER BY employee_id;




