-- Which warehouse holds most stock value?
SELECT warehouse AS segment_key, sum(value) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY warehouse ORDER BY result DESC, segment_key;

-- Which item ties up most capital?
SELECT product AS segment_key, sum(value) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY product ORDER BY result DESC, segment_key;

-- Which category has most shortages?
SELECT category AS segment_key, sum(short) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY category ORDER BY result DESC, segment_key;

-- Where is idle capital highest?
SELECT warehouse AS segment_key, sum(case when speed='Dead' then value else 0 end) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY warehouse ORDER BY result DESC, segment_key;

-- Which category needs most replenishment?
SELECT category AS segment_key, sum(reorder) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY category ORDER BY result DESC, segment_key;

-- Which supplier has the longest lead time?
SELECT supplier AS segment_key, avg(1.0*[lead]) AS result FROM FactSupplierDelivery GROUP BY supplier ORDER BY result DESC, segment_key;

-- Which supplier accounts for most spend?
SELECT supplier AS segment_key, sum(spend) AS result FROM FactPurchase GROUP BY supplier ORDER BY result DESC, segment_key;

-- Which unit wastes most material?
SELECT unit AS segment_key, sum(waste) AS result FROM FactProduction GROUP BY unit ORDER BY result DESC, segment_key;

-- Which unit has highest plan attainment?
SELECT unit AS segment_key, sum(actual)*1.0/sum(planned) AS result FROM FactProduction GROUP BY unit ORDER BY result DESC, segment_key;

-- Which category has greatest price variance in INR?
SELECT category AS segment_key, sum(ppv) AS result FROM FactPurchase GROUP BY category ORDER BY result DESC, segment_key;

-- Highest average turnover
SELECT category AS segment_key, avg(turnover) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY category ORDER BY result DESC, segment_key;

-- Highest warehouse occupancy
SELECT warehouse AS segment_key, avg(utilization) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY warehouse ORDER BY result DESC, segment_key;

-- Largest safety buffer
SELECT product AS segment_key, sum(safety) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY product ORDER BY result DESC, segment_key;

-- Excess by class
SELECT abc AS segment_key, sum(excess) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY abc ORDER BY result DESC, segment_key;

-- Longest inactivity
SELECT category AS segment_key, max(age) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY category ORDER BY result DESC, segment_key;

-- Units sold per period
SELECT date AS segment_key, sum(issued) AS result FROM FactSales GROUP BY date ORDER BY result DESC, segment_key;

-- Output cost by unit
SELECT unit AS segment_key, sum(production_cost) AS result FROM FactProduction GROUP BY unit ORDER BY result DESC, segment_key;

-- Rejection share by supplier
SELECT supplier AS segment_key, sum(rejects)*1.0/sum(actual+rejects) AS result FROM FactSupplierDelivery GROUP BY supplier ORDER BY result DESC, segment_key;

-- Delayed orders
SELECT supplier AS segment_key, sum(1-ontime) AS result FROM FactSupplierDelivery GROUP BY supplier ORDER BY result DESC, segment_key;

-- Vendor score
SELECT supplier AS segment_key, avg(score) AS result FROM FactSupplierDelivery GROUP BY supplier ORDER BY result DESC, segment_key;

-- Class contribution
SELECT xyz AS segment_key, sum(running) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY xyz ORDER BY result DESC, segment_key;

-- Demand by plant
SELECT unit AS segment_key, sum(demand) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY unit ORDER BY result DESC, segment_key;

-- Coverage by class
SELECT abc AS segment_key, avg(cover) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY abc ORDER BY result DESC, segment_key;

-- Period totals and neighbors
WITH series AS (SELECT date, SUM(value) AS total FROM FactInventorySnapshot GROUP BY date) SELECT *, LAG(total) OVER(ORDER BY date) AS prior_total, LEAD(total) OVER(ORDER BY date) AS next_total, AVG(1.0*total) OVER(ORDER BY date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS rolling_mean FROM series;

-- Rank observations within date
SELECT date,row_id, RANK() OVER(PARTITION BY date ORDER BY value DESC) AS position_rank, ROW_NUMBER() OVER(PARTITION BY date ORDER BY value DESC,row_id) AS tie_break FROM FactInventorySnapshot;

-- Reconstruct balances
SELECT m.*, s.opening + SUM(quantity) OVER(PARTITION BY m.product,m.warehouse,m.date ORDER BY m.[sequence]) AS balance FROM FactInventoryMovement m JOIN FactInventorySnapshot s ON m.product=s.product AND m.warehouse=s.warehouse AND m.date=s.date;

-- Compare prior year and month
WITH v AS (SELECT date,sum(value) AS total FROM FactInventorySnapshot GROUP BY date) SELECT date,total-LAG(total,12) OVER(ORDER BY date) AS yoy,total-LAG(total) OVER(ORDER BY date) AS mom FROM v;

-- Cumulative value distribution
SELECT product, warehouse,SUM(value) OVER(ORDER BY value DESC,product,warehouse)*1.0/SUM(value) OVER() AS fraction FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot);