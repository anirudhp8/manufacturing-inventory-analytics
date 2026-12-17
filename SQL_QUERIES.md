# Analysis workbook

Execute analytics.sql one statement at a time in SQLite against output/analysis.db. Use sqlserver.sql only in an isolated SQL Server instance for a new demo database. Import generated CSVs in dependency order. T-SQL uses SUBSTRING in place of substr.

## 1. Which warehouse holds most stock value?

Compare groups in descending order. The first row is the leading group. The latest snapshot avoids adding monthly balances.

```sql
SELECT warehouse AS segment_key, sum(value) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY warehouse ORDER BY result DESC, segment_key;
```

## 2. Which item ties up most capital?

Compare groups in descending order. The first row is the leading group. The latest snapshot avoids adding monthly balances.

```sql
SELECT product AS segment_key, sum(value) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY product ORDER BY result DESC, segment_key;
```

## 3. Which category has most shortages?

Compare groups in descending order. The first row is the leading group. The latest snapshot avoids adding monthly balances.

```sql
SELECT category AS segment_key, sum(short) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY category ORDER BY result DESC, segment_key;
```

## 4. Where is idle capital highest?

Compare groups in descending order. The first row is the leading group. The latest snapshot avoids adding monthly balances.

```sql
SELECT warehouse AS segment_key, sum(case when speed='Dead' then value else 0 end) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY warehouse ORDER BY result DESC, segment_key;
```

## 5. Which category needs most replenishment?

Compare groups in descending order. The first row is the leading group. The latest snapshot avoids adding monthly balances.

```sql
SELECT category AS segment_key, sum(reorder) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY category ORDER BY result DESC, segment_key;
```

## 6. Which supplier has the longest lead time?

Compare groups in descending order. The first row is the leading group. Use counts alongside totals when comparing volumes.

```sql
SELECT supplier AS segment_key, avg(lead) AS result FROM FactSupplierDelivery GROUP BY supplier ORDER BY result DESC, segment_key;
```

## 7. Which supplier accounts for most spend?

Compare groups in descending order. The first row is the leading group. Use counts alongside totals when comparing volumes.

```sql
SELECT supplier AS segment_key, sum(spend) AS result FROM FactPurchase GROUP BY supplier ORDER BY result DESC, segment_key;
```

## 8. Which unit wastes most material?

Compare groups in descending order. The first row is the leading group. Use counts alongside totals when comparing volumes.

```sql
SELECT unit AS segment_key, sum(waste) AS result FROM FactProduction GROUP BY unit ORDER BY result DESC, segment_key;
```

## 9. Which unit has highest plan attainment?

Compare groups in descending order. The first row is the leading group. Use counts alongside totals when comparing volumes.

```sql
SELECT unit AS segment_key, sum(actual)*1.0/sum(planned) AS result FROM FactProduction GROUP BY unit ORDER BY result DESC, segment_key;
```

## 10. Which category has greatest price variance in INR?

Compare groups in descending order. The first row is the leading group. Use counts alongside totals when comparing volumes.

```sql
SELECT category AS segment_key, sum(ppv) AS result FROM FactPurchase GROUP BY category ORDER BY result DESC, segment_key;
```

## 11. Highest average turnover

Compare groups in descending order. The first row is the leading group. The latest snapshot avoids adding monthly balances.

```sql
SELECT category AS segment_key, avg(turnover) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY category ORDER BY result DESC, segment_key;
```

## 12. Highest warehouse occupancy

Compare groups in descending order. The first row is the leading group. The latest snapshot avoids adding monthly balances.

```sql
SELECT warehouse AS segment_key, avg(utilization) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY warehouse ORDER BY result DESC, segment_key;
```

## 13. Largest safety buffer

Compare groups in descending order. The first row is the leading group. The latest snapshot avoids adding monthly balances.

```sql
SELECT product AS segment_key, sum(safety) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY product ORDER BY result DESC, segment_key;
```

## 14. Excess by class

Compare groups in descending order. The first row is the leading group. The latest snapshot avoids adding monthly balances.

```sql
SELECT abc AS segment_key, sum(excess) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY abc ORDER BY result DESC, segment_key;
```

## 15. Longest inactivity

Compare groups in descending order. The first row is the leading group. The latest snapshot avoids adding monthly balances.

```sql
SELECT category AS segment_key, max(age) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY category ORDER BY result DESC, segment_key;
```

## 16. Units sold per period

Compare groups in descending order. The first row is the leading group. Use counts alongside totals when comparing volumes.

```sql
SELECT date AS segment_key, sum(issued) AS result FROM FactSales GROUP BY date ORDER BY result DESC, segment_key;
```

## 17. Output cost by unit

Compare groups in descending order. The first row is the leading group. Use counts alongside totals when comparing volumes.

```sql
SELECT unit AS segment_key, sum(production_cost) AS result FROM FactProduction GROUP BY unit ORDER BY result DESC, segment_key;
```

## 18. Rejection share by supplier

Compare groups in descending order. The first row is the leading group. Use counts alongside totals when comparing volumes.

```sql
SELECT supplier AS segment_key, sum(rejects)*1.0/sum(actual+rejects) AS result FROM FactSupplierDelivery GROUP BY supplier ORDER BY result DESC, segment_key;
```

## 19. Delayed orders

Compare groups in descending order. The first row is the leading group. Use counts alongside totals when comparing volumes.

```sql
SELECT supplier AS segment_key, sum(1-ontime) AS result FROM FactSupplierDelivery GROUP BY supplier ORDER BY result DESC, segment_key;
```

## 20. Vendor score

Compare groups in descending order. The first row is the leading group. Use counts alongside totals when comparing volumes.

```sql
SELECT supplier AS segment_key, avg(score) AS result FROM FactSupplierDelivery GROUP BY supplier ORDER BY result DESC, segment_key;
```

## 21. Class contribution

Compare groups in descending order. The first row is the leading group. The latest snapshot avoids adding monthly balances.

```sql
SELECT xyz AS segment_key, sum(running) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY xyz ORDER BY result DESC, segment_key;
```

## 22. Demand by plant

Compare groups in descending order. The first row is the leading group. The latest snapshot avoids adding monthly balances.

```sql
SELECT unit AS segment_key, sum(demand) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY unit ORDER BY result DESC, segment_key;
```

## 23. Coverage by class

Compare groups in descending order. The first row is the leading group. The latest snapshot avoids adding monthly balances.

```sql
SELECT abc AS segment_key, avg(cover) AS result FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot) GROUP BY abc ORDER BY result DESC, segment_key;
```

## 24. Period totals and neighbors

Trace the window partition and order before interpreting the result. Equal values can tie in a rank, while row_id provides a stable tie break.

```sql
WITH series AS (SELECT date, SUM(value) AS total FROM FactInventorySnapshot GROUP BY date) SELECT *, LAG(total) OVER(ORDER BY date) AS prior_total, LEAD(total) OVER(ORDER BY date) AS next_total, AVG(total) OVER(ORDER BY date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS rolling_mean FROM series;
```

## 25. Rank observations within date

Trace the window partition and order before interpreting the result. Equal values can tie in a rank, while row_id provides a stable tie break.

```sql
SELECT date,row_id, RANK() OVER(PARTITION BY date ORDER BY value DESC) AS position_rank, ROW_NUMBER() OVER(PARTITION BY date ORDER BY value DESC,row_id) AS tie_break FROM FactInventorySnapshot;
```

## 26. Reconstruct balances

Trace the window partition and order before interpreting the result. Equal values can tie in a rank, while row_id provides a stable tie break.

```sql
SELECT m.*, s.opening + SUM(quantity) OVER(PARTITION BY m.product,m.warehouse,m.date ORDER BY m.sequence) AS balance FROM FactInventoryMovement m JOIN FactInventorySnapshot s ON m.product=s.product AND m.warehouse=s.warehouse AND m.date=s.date;
```

## 27. Compare prior year and month

Trace the window partition and order before interpreting the result. Equal values can tie in a rank, while row_id provides a stable tie break.

```sql
WITH v AS (SELECT date,sum(value) AS total FROM FactInventorySnapshot GROUP BY date) SELECT date,total-LAG(total,12) OVER(ORDER BY date) AS yoy,total-LAG(total) OVER(ORDER BY date) AS mom FROM v;
```

## 28. Cumulative value distribution

Trace the window partition and order before interpreting the result. Equal values can tie in a rank, while row_id provides a stable tie break.

```sql
SELECT product, warehouse,SUM(value) OVER(ORDER BY value DESC,product,warehouse)*1.0/SUM(value) OVER() AS fraction FROM FactInventorySnapshot WHERE date=(SELECT MAX(date) FROM FactInventorySnapshot);
```