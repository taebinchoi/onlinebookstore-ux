import numpy as np
from scipy.stats import norm

SEED = 20261223          # 난수 시드
REPS = 20_000            # 조건별 반복 횟수
ALPHA, POWER = 0.05, 0.80

# 공개 로그: 장바구니 -> 결제 시작 -> 구매
P0 = 5_657 / 12_545      # 결제 시작 비율
BUY = 2_915 / 5_657      # 결제를 시작한 이용자의 구매 비율

# 화면 시안: 쿠폰 적용 전 금액과 쿠폰 금액
PRICE = {"1차": 36_220, "2차": 72_440}   # 한 권, 두 권
HELD, NEW = 1_000, 3_000                 # 보유 쿠폰, 새로 받는 쿠폰
MORE, BIG = 100_440, 5_000               # 3차: 책 추가 시 금액, 쿠폰

# 가정한 값(근거는 표 13)
MARGIN = 0.16            # 쿠폰 적용 전 이익률
USE_A, USE_B = 0.3, 0.6  # 3,000원 쿠폰 사용 비율(1차, 2차 화면)


def screen(rng, n, p, price, use):
    # 이용자 n명의 구매자 수와 이익
    buy = rng.binomial(rng.binomial(n, p, REPS), BUY)
    new = rng.binomial(buy, use)
    return buy, buy * (price * MARGIN - HELD) - new * (NEW - HELD)


def compare(name, lift, n=10_000):
    # 1차: 현재 화면과 1차 화면 비교 / 2차: 1차 화면과 2차 화면 비교
    rng = np.random.default_rng(SEED)
    a, b = (USE_A, USE_B) if name == "2차" else (0, 0)
    buy0, gain0 = screen(rng, n, P0, PRICE[name], a)
    buy1, gain1 = screen(rng, n, P0 + lift, PRICE[name], b)
    change = gain1 / gain0 - 1
    return (buy1.mean() - buy0.mean(), gain1.mean() / gain0.mean() - 1,
            *np.percentile(change, [2.5, 97.5]), (change > 0).mean())


def third(lift, up, n=10_000):
    # 2차 화면과 3차 화면 비교, up: 책을 추가하는 구매자의 비율
    rng = np.random.default_rng(SEED)
    _, gain0 = screen(rng, n, P0, PRICE["2차"], USE_B)
    buy = rng.binomial(rng.binomial(n, P0 + lift, REPS), BUY)
    more = rng.binomial(buy, up)
    new = rng.binomial(buy - more, USE_B)
    gain1 = (more * (MORE * MARGIN - BIG) - new * (NEW - HELD)
             + (buy - more) * (PRICE["2차"] * MARGIN - HELD))
    return gain1.mean() / gain0.mean() - 1


def break_even(price=72_440, new=NEW, margin=MARGIN, use=USE_B):
    # 2차 화면의 이익이 1차 화면과 같아지는 결제 시작 비율
    gain = price * margin - HELD
    return P0 * (gain - (new - HELD) * USE_A) / (gain - (new - HELD) * use)


def power(rng, n, lift):
    # 검정력: 새 화면의 결제 시작 비율이 유의하게 높게 나타난 비율
    a, b = rng.binomial(n, P0, REPS), rng.binomial(n, P0 + lift, REPS)
    pooled = (a + b) / (2 * n)
    z = (b - a) / n / np.sqrt(2 * pooled * (1 - pooled) / n)
    return (z > norm.ppf(1 - ALPHA / 2)).mean()


def required_n(lift):
    # 목표 검정력에 필요한 한 화면당 인원
    p1, z = P0 + lift, norm.ppf(1 - ALPHA / 2) + norm.ppf(POWER)
    return int(np.ceil(z**2 * (P0 * (1 - P0) + p1 * (1 - p1)) / lift**2))


for name in PRICE:
    for lift in (0, 0.01, 0.02, 0.03, 0.05):
        buy, gain, low, high, win = compare(name, lift)
        print(f"{name} +{lift:.0%}p 구매 {buy:+.0f}명 이익 {gain:+.1%}"
              f" ({low:+.1%}~{high:+.1%}) 이익 증가 {win:.0%}")
for up in (0.05, 0.10, 0.20):
    print(f"3차 책 추가 {up:.0%}",
          [f"{third(d, up):+.1%}" for d in (-0.03, -0.02, -0.01, 0, 0.01)])
print(f"손익분기 결제 시작 비율 {break_even():.1%}")
rng = np.random.default_rng(SEED)
for n in (1_000, 2_000, 6_272, 10_000, 20_000):
    print(n, [f"{power(rng, n, d):.0%}" for d in (0, 0.01, 0.02, 0.03, 0.05)])
for d in (0.01, 0.02, 0.03):
    print(f"+{d:.0%}p", required_n(d))
