-- Monthly region grain; UNION of keys retains target-only and sales-only groups.
WITH actual AS (
 SELECT substr(order_date,1,7) AS month, region,
        SUM(revenue) AS revenue, SUM(units) AS units, COUNT(*) AS orders
 FROM sales GROUP BY 1,2
), keys AS (
 SELECT month,region FROM actual
 UNION SELECT month,region FROM targets
)
SELECT k.month,k.region,COALESCE(a.revenue,0) AS revenue,
       COALESCE(a.units,0) AS units,COALESCE(a.orders,0) AS orders,
       t.target, CASE WHEN t.target>0 THEN ROUND(100.0*COALESCE(a.revenue,0)/t.target,2) END AS achievement_pct,
       CASE WHEN t.target IS NULL THEN 'Missing target'
            WHEN COALESCE(a.revenue,0)>=t.target THEN 'Met'
            ELSE 'Below target' END AS target_status
FROM keys k LEFT JOIN actual a ON a.month=k.month AND a.region=k.region
LEFT JOIN targets t ON t.month=k.month AND t.region=k.region
ORDER BY k.month,k.region;
