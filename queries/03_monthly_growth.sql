WITH monthly AS (
    SELECT b.branch_name,d.month_start,SUM(f.revenue) AS revenue
    FROM fact_visit f JOIN dim_branch b ON b.branch_sk=f.event_branch_sk
    JOIN dim_date d ON d.day=f.event_day
    GROUP BY b.branch_name,d.month_start
), prev AS (
    SELECT *,LAG(revenue) OVER(PARTITION BY branch_name ORDER BY month_start) AS previous_revenue
    FROM monthly
)
SELECT branch_name,month_start,revenue,previous_revenue,
       ROUND(100.0*(revenue-previous_revenue)/NULLIF(previous_revenue,0),2) AS growth_pct
FROM prev ORDER BY branch_name,month_start
