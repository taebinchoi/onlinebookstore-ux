# 사용자 행동 데이터를 활용한 온라인 서점 장바구니 UX 개선 연구

교보문고의 쿠폰 표시 방식을 중심으로 한 장바구니 화면 개선안 설계 및 A/B 테스트 계획

**[보고서 전문(PDF, 30쪽)](report/bookstore-cart-ux-report.pdf)**

## 주요 결과

- **이탈 지점**: 장바구니 이용자 12,545명 중 결제 시작 45%, 전체 단계 중 이탈 최다
- **개선안**: 쿠폰 할인을 장바구니에서 미리 보여주는 화면 3종
- **예상 이익**: 결제 시작 비율 2%p 상승 시 1차 화면 약 4% 증가, 2차 화면 약 2% 감소
- **필요 인원**: 2%p 차이 검증에 화면당 약 9,700명

| 단계 | 이용자(명) | 이전 단계 대비 |
|---|---:|---:|
| 장바구니 담기 | 12,545 | - |
| 결제 시작 | 5,657 | 45% |
| 결제 정보 입력 | 3,655 | 65% |
| 구매 | 2,915 | 80% |

## 구성

| 파일 | 내용 |
|---|---|
| `report/bookstore-cart-ux-report.pdf` | 최종 보고서 |
| `sql/01_event_counts_one_day.sql` | 하루 동안의 행동 횟수 |
| `sql/02_user_counts_one_day.sql` | 하루 동안의 이용자 수 |
| `sql/03_funnel.sql` | 구매 단계별 이용자 수 |
| `sql/04_by_device.sql` | 기기별 비교 |
| `sql/05_by_visits.sql` | 방문 횟수별 비교 |
| `sql/06_purchase_timing.sql` | 장바구니에 담은 날과 구매한 날 비교 |
| `simulation/cart_mockup_simulation.py` | 화면별 이익, 검정력, 필요 인원 계산 |

## 데이터

- Google 공개 GA4 샘플 `bigquery-public-data.ga4_obfuscated_sample_ecommerce`
- 기간: 2020-11-01 ~ 2021-01-31

## 실행 방법

**SQL**: [BigQuery](https://console.cloud.google.com/bigquery) 콘솔에 붙여넣어 실행

**시뮬레이션**: Python 3.13, 난수 시드 고정

```bash
pip install -r requirements.txt
python simulation/cart_mockup_simulation.py
```

## 한계

- 교보문고가 아닌 Google 굿즈 쇼핑몰의 로그, 일부 값은 비식별 처리로 변형
- 퍼널은 행동 여부만 집계, 행동 순서는 미반영
- 결제 시작 비율의 변화, 쿠폰 사용 비율, 책 추가 비율은 선행 연구를 참고한 가정값(근거는 보고서 표 13)
- 실제 효과는 A/B 테스트로 검증 필요
