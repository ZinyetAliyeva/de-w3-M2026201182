SELECT i.item_id,i.title,i.category,i.price
FROM dim_item i
WHERE NOT EXISTS (SELECT 1 FROM fact_visit f WHERE f.item_sk=i.item_sk)
ORDER BY i.item_id
