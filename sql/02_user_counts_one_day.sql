-- 하루(2021-01-31) 동안 각 행동을 한 이용자 수
-- 한 이용자가 같은 행동을 반복할 수 있으므로 횟수 대신 이용자 수로 집계한다.
SELECT event_name, COUNT(DISTINCT user_pseudo_id) AS users
FROM `bigquery-public-data.ga4_obfuscated_sample_ecommerce.events_20210131`
WHERE event_name IN ('view_item', 'add_to_cart', 'purchase')
GROUP BY event_name
ORDER BY users DESC;
