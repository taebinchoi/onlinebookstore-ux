-- 하루(2021-01-31) 동안 각 행동이 발생한 횟수
SELECT event_name, COUNT(*) AS cnt
FROM `bigquery-public-data.ga4_obfuscated_sample_ecommerce.events_20210131`
GROUP BY event_name
ORDER BY cnt DESC;
