-- 기기별 결제 시작 비율과 구매율 (보고서 표 5)
-- 여러 기기를 사용한 이용자는 기기마다 한 번씩 집계된다.
WITH user_actions AS (
  SELECT
    user_pseudo_id,
    device.category AS device,
    COUNTIF(event_name = 'add_to_cart') AS carts,
    COUNTIF(event_name = 'begin_checkout') AS checkouts,
    COUNTIF(event_name = 'purchase') AS purchases
  FROM `bigquery-public-data.ga4_obfuscated_sample_ecommerce.events_*`
  GROUP BY user_pseudo_id, device
)
SELECT
  device,
  COUNT(*) AS cart_users,
  ROUND(COUNTIF(checkouts > 0) / COUNT(*) * 100, 1) AS checkout_rate,
  ROUND(COUNTIF(purchases > 0) / COUNT(*) * 100, 1) AS purchase_rate
FROM user_actions
WHERE carts > 0
GROUP BY device
ORDER BY cart_users DESC;
