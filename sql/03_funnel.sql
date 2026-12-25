-- 3개월(2020-11-01 ~ 2021-01-31) 구매 단계별 이용자 수 (보고서 표 4)
-- 각 행동을 한 적이 있는지만 확인하며, 행동의 순서는 확인하지 않는다.
WITH user_actions AS (
  SELECT
    user_pseudo_id,
    COUNTIF(event_name = 'add_to_cart') AS carts,
    COUNTIF(event_name = 'begin_checkout') AS checkouts,
    COUNTIF(event_name = 'add_payment_info') AS payments,
    COUNTIF(event_name = 'purchase') AS purchases
  FROM `bigquery-public-data.ga4_obfuscated_sample_ecommerce.events_*`
  GROUP BY user_pseudo_id
)
SELECT
  COUNT(*) AS cart_users,
  COUNTIF(checkouts > 0) AS started_checkout,
  COUNTIF(payments > 0) AS entered_payment,
  COUNTIF(purchases > 0) AS purchased
FROM user_actions
WHERE carts > 0;
