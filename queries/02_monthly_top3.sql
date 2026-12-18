WITH item_month AS (
    SELECT d.month_start,i.item_id,i.title,SUM(f.quantity) AS quantity,
           SUM(f.revenue) AS revenue
    FROM fact_visit f JOIN dim_date d ON d.day=f.event_day
    JOIN dim_item i ON i.item_sk=f.item_sk
    GROUP BY d.month_start,i.item_id,i.title
), ranked AS (
    SELECT *,DENSE_RANK() OVER(PARTITION BY month_start ORDER BY quantity DESC) AS place
    FROM item_month
)
SELECT * FROM ranked WHERE place<=3 ORDER BY month_start,place,item_id
