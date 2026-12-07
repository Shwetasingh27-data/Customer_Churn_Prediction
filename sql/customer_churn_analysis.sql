CREATE DATABASE customer_churn_db;
USE customer_churn_db;
CREATE TABLE customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(100),
    gender VARCHAR(20),
    tenure INT,
    monthly_charges DECIMAL(10,2),
    contract VARCHAR(50),
    internet_service VARCHAR(50)
);
INSERT INTO customers
(customer_name, gender, tenure, monthly_charges, contract, internet_service)
VALUES
('Rahul Sharma', 'Male', 12, 70.50, 'Month-to-month', 'Fiber optic'),
('Priya Patel', 'Female', 24, 85.20, 'One year', 'DSL'),
('Amit Singh', 'Male', 6, 55.00, 'Month-to-month', 'DSL'),
('Neha Verma', 'Female', 36, 90.75, 'Two year', 'Fiber optic'),
('Karan Shah', 'Male', 18, 65.30, 'One year', 'No');
SELECT * FROM customers;
SELECT * 
FROM customers
WHERE gender = 'Female';
SELECT *
FROM customers
WHERE monthly_charges > 70;
SELECT *
FROM customers
WHERE gender = 'Female'
AND monthly_charges > 70;
SELECT *
FROM customers
WHERE gender = 'Male'
OR contract = 'Two year';
SELECT *
FROM customers
WHERE tenure > 12
AND monthly_charges > 70;
SELECT *
FROM customers
ORDER BY monthly_charges ASC;
SELECT *
FROM customers
ORDER BY monthly_charges DESC;
SELECT *
FROM customers
ORDER BY tenure DESC;
SELECT *
FROM customers
LIMIT 3;
SELECT *
FROM customers
ORDER BY monthly_charges DESC
LIMIT 2;
SELECT *
FROM customers
ORDER BY tenure DESC
LIMIT 1;
SELECT COUNT(*) AS total_customers
FROM customers;
SELECT SUM(monthly_charges) AS total_charges
FROM customers;
SELECT AVG(monthly_charges) AS average_charges
FROM customers;
SELECT MAX(monthly_charges) AS highest_charge
FROM customers;
SELECT MIN(monthly_charges) AS lowest_charge
FROM customers;
SELECT
    gender,
    COUNT(*) AS total_customers
FROM customers
GROUP BY gender;
SELECT
    contract,
    COUNT(*) AS total_customers
FROM customers
GROUP BY contract;
SELECT
    contract,
    AVG(monthly_charges) AS average_charges
FROM customers
GROUP BY contract;
SELECT
    contract,
    COUNT(*) AS total_customers
FROM customers
GROUP BY contract
HAVING COUNT(*) > 1;
SELECT
    internet_service,
    AVG(monthly_charges) AS average_charges
FROM customers
GROUP BY internet_service
HAVING AVG(monthly_charges) > 60;
SELECT DISTINCT contract
FROM customers;
SELECT DISTINCT internet_service
FROM customers;
SELECT DISTINCT internet_service
FROM customers;
SELECT DISTINCT gender
FROM customers;
SELECT COUNT(DISTINCT contract) AS unique_contracts
FROM customers;
SELECT *
FROM customers
WHERE customer_name LIKE 'R%';
SELECT *
FROM customers
WHERE gender IN ('Male', 'Female');
SELECT *
FROM customers
WHERE tenure BETWEEN 12 AND 36;
UPDATE customers
SET monthly_charges = 75.00
WHERE customer_name = 'Rahul Sharma';
DELETE FROM customers
WHERE customer_name = 'Rahul Sharma';
CREATE TABLE payments (
    payment_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT,
    payment_amount DECIMAL(10,2),
    payment_date DATE,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);
INSERT INTO payments
(customer_id, payment_amount, payment_date)
VALUES
(1, 75.00, '2026-11-01'),
(2, 85.20, '2026-11-02'),
(3, 55.00, '2026-11-03'),
(4, 90.75, '2026-11-04');
SELECT
    customers.customer_id,
    customers.customer_name,
    payments.payment_amount,
    payments.payment_date
FROM customers
INNER JOIN payments
ON customers.customer_id = payments.customer_id;
SELECT
    customers.customer_id,
    customers.customer_name,
    payments.payment_amount
FROM customers
LEFT JOIN payments
ON customers.customer_id = payments.customer_id;
SELECT c.customer_name, p.payment_amount
FROM customers c
RIGHT JOIN payments p
ON c.customer_id = p.customer_id;
SELECT c.customer_name, p.payment_amount
FROM customers c
CROSS JOIN payments p;
CREATE TABLE departments (
    department_id INT PRIMARY KEY,
    department_name VARCHAR(100)
);
CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    employee_name VARCHAR(100),
    department_id INT,
    FOREIGN KEY (department_id)
    REFERENCES departments(department_id)
);
SELECT *
FROM customers
WHERE monthly_charges > (
    SELECT AVG(monthly_charges)
    FROM customers
);
SELECT
    customer_name,
    monthly_charges,
    CASE
        WHEN monthly_charges >= 80 THEN 'High'
        WHEN monthly_charges >= 60 THEN 'Medium'
        ELSE 'Low'
    END AS charge_category
FROM customers;
SELECT CURDATE();
SELECT NOW();
SELECT YEAR(payment_date)
FROM payments;
SELECT MONTH(payment_date)
FROM payments;
SELECT DATEDIFF(CURDATE(), payment_date)
FROM payments;
SELECT
    customer_name,
    monthly_charges,
    ROW_NUMBER() OVER (
        ORDER BY monthly_charges DESC
    ) AS row_num
FROM customers;
SELECT
    customer_name,
    monthly_charges,
    RANK() OVER (
        ORDER BY monthly_charges DESC
    ) AS customer_rank
FROM customers;
SELECT
    customer_name,
    monthly_charges,
    DENSE_RANK() OVER (
        ORDER BY monthly_charges DESC
    ) AS customer_rank
FROM customers;
SELECT
    customer_name,
    gender,
    monthly_charges,
    RANK() OVER (
        PARTITION BY gender
        ORDER BY monthly_charges DESC
    ) AS gender_rank
FROM customers;
WITH high_value_customers AS (
    SELECT *
    FROM customers
    WHERE monthly_charges > 70
)
SELECT *
FROM high_value_customers;
SELECT COUNT(*) AS total_customers
FROM customers;
SELECT gender, COUNT(*) AS total
FROM customers
GROUP BY gender;
SELECT contract, AVG(monthly_charges) AS avg_charges
FROM customers
GROUP BY contract;
SELECT MAX(monthly_charges)
FROM customers;
SELECT customer_name, monthly_charges
FROM customers
ORDER BY monthly_charges DESC
LIMIT 3;
SELECT c.customer_name
FROM customers c
LEFT JOIN payments p
ON c.customer_id = p.customer_id
WHERE p.customer_id IS NULL;
SELECT COUNT(*) AS churned_customers
FROM churn_data
WHERE Churn = 'Yes';
SELECT
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS churn_rate
FROM churn_data;
SELECT
    Contract,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS churned_customers
FROM churn_data
GROUP BY Contract;
SELECT COUNT(*) AS total_records
FROM churn_data;
SELECT *
FROM churn_data
LIMIT 5;
DESCRIBE churn_data;
SELECT
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned_customers,
    SUM(CASE WHEN Churn = 'No' THEN 1 ELSE 0 END) AS retained_customers
FROM churn_data;
SELECT
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS churn_rate
FROM churn_data;
SELECT
    Contract,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned_customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS churn_rate
FROM churn_data
GROUP BY Contract
ORDER BY churn_rate DESC;
-- 4. Internet Service-wise Churn Analysis

SELECT
    InternetService,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned_customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS churn_rate
FROM churn_data
GROUP BY InternetService
ORDER BY churn_rate DESC;

USE customer_churn_db;

-- 4. Internet Service-wise Churn Analysis
SELECT
    InternetService,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned_customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2
    ) AS churn_rate
FROM churn_data
GROUP BY InternetService
ORDER BY churn_rate DESC;


-- 5. Payment Method-wise Churn Analysis
SELECT
    PaymentMethod,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned_customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2
    ) AS churn_rate
FROM churn_data
GROUP BY PaymentMethod
ORDER BY churn_rate DESC;


-- 6. Tenure Group-wise Churn Analysis
SELECT
    CASE
        WHEN tenure <= 12 THEN '0-12 Months'
        WHEN tenure <= 24 THEN '13-24 Months'
        WHEN tenure <= 48 THEN '25-48 Months'
        ELSE '49+ Months'
    END AS tenure_group,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned_customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2
    ) AS churn_rate
FROM churn_data
GROUP BY tenure_group
ORDER BY MIN(tenure);


-- 7. Senior Citizen-wise Churn Analysis
SELECT
    SeniorCitizen,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned_customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2
    ) AS churn_rate
FROM churn_data
GROUP BY SeniorCitizen;


-- 8. Monthly Charges and Churn Analysis
SELECT
    Churn,
    COUNT(*) AS total_customers,
    ROUND(AVG(MonthlyCharges), 2) AS average_monthly_charges
FROM churn_data
GROUP BY Churn;


-- 9. High Monthly Charges Customers
SELECT
    customerID,
    tenure,
    Contract,
    MonthlyCharges,
    Churn
FROM churn_data
WHERE MonthlyCharges > (
    SELECT AVG(MonthlyCharges) FROM churn_data
)
ORDER BY MonthlyCharges DESC
LIMIT 20;


-- 10. Overall Business Summary
SELECT
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned_customers,
    SUM(CASE WHEN Churn = 'No' THEN 1 ELSE 0 END) AS retained_customers,
    ROUND(AVG(MonthlyCharges), 2) AS average_monthly_charges,
    ROUND(AVG(tenure), 2) AS average_tenure,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2
    ) AS overall_churn_rate
FROM churn_data;

USE customer_churn_db;

CREATE TABLE prediction_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id VARCHAR(50),
    churn_probability DECIMAL(6,2),
    prediction VARCHAR(20),
    threshold_value DECIMAL(4,2),
    prediction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

DESCRIBE prediction_history;USE customer_churn_db;

SELECT * 
FROM prediction_history
ORDER BY id DESC;