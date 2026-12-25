-- 장바구니에 처음 담은 날과 처음 구매한 날의 비교 (보고서 4.1절)
WITH user_dates AS (
  SELECT
    user_pseudo_id,
    MIN(IF(event_name = 'add_to_cart', event_date, NULL)) AS first_cart,
    MIN(IF(event_name = 'purchase', event_date, NULL)) AS first_purchase
  FROM `bigquery-public-data.ga4_obfuscated_sample_ecommerce.events_*`
  GROUP BY user_pseudo_id
)
SELECT
  CASE
    WHEN first_purchase = first_cart THEN '담은 날 구매'
    WHEN first_purchase > first_cart THEN '다음 날 이후 구매'
    ELSE '담기 전에 구매'
  END AS timing,
  COUNT(*) AS buyers
FROM user_dates
WHERE first_cart IS NOT NULL AND first_purchase IS NOT NULL
GROUP BY timing
ORDER BY buyers DESC;
