-- 방문 횟수별 결제 시작 비율과 구매율 (보고서 표 5)
WITH user_actions AS (
  SELECT
    user_pseudo_id,
    COUNTIF(event_name = 'session_start') AS visits,
    COUNTIF(event_name = 'add_to_cart') AS carts,
    COUNTIF(event_name = 'begin_checkout') AS checkouts,
    COUNTIF(event_name = 'purchase') AS purchases
  FROM `bigquery-public-data.ga4_obfuscated_sample_ecommerce.events_*`
  GROUP BY user_pseudo_id
)
SELECT
  IF(visits >= 2, '2회 이상', '1회 이하') AS visit_group,
  COUNT(*) AS cart_users,
  ROUND(COUNTIF(checkouts > 0) / COUNT(*) * 100, 1) AS checkout_rate,
  ROUND(COUNTIF(purchases > 0) / COUNT(*) * 100, 1) AS purchase_rate
FROM user_actions
WHERE carts > 0
GROUP BY visit_group;
