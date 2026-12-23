# Linear regression: the iced-coffee bet in Melbourne.
# Can one straight line, learned from 40 old days, beat a barista's gut at guessing sales?
import numpy as np
from sklearn.linear_model import LinearRegression

rng = np.random.default_rng(21)

def days(n):
    """Make n made-up café days: the morning temperature (deg C) and iced coffees sold.
    Hidden rule (nobody in the café knows it): 6 more cups per degree, minus 40,
    plus everyday surprises (a bus tour, a rainy lunch, a football match)."""
    temp = rng.uniform(12, 38, n).round()
    cups = -40 + 6 * temp + rng.normal(0, 12, n)
    return temp, cups.clip(0).round()

temp, cups = days(40)          # last 40 days: what Leo learns from
new_t, new_c = days(14)        # the two-week bet

# 1) Maya's gut: prepare for 100 iced coffees, every day
maya = np.full(len(new_t), 100)
print(f"Maya's gut, average miss: {np.abs(maya - new_c).mean():.0f} cups a day")

# 2) Try many lines by hand: score each by adding up its squared misses
best = None
for start in range(-100, 51):              # starting value: -100 .. 50
    for per_deg in np.arange(0, 10.1, 0.5):  # cups per degree: 0 .. 10
        score = ((cups - (start + per_deg * temp)) ** 2).sum()
        if best is None or score < best[0]:
            best = (score, start, per_deg)
print(f"Best of {151*21:,} lines tried: {best[1]} + {best[2]} x temperature")

# 3) Linear regression finds the exact best line in one step
model = LinearRegression().fit(temp.reshape(-1, 1), cups)
a, b = model.intercept_, model.coef_[0]
print(f"Linear regression line: cups = {a:.1f} + {b:.2f} x temperature")

# 4) The same line by hand, with the two recipes
xm, ym = temp.mean(), cups.mean()
top, bottom = ((temp - xm) * (cups - ym)).sum(), ((temp - xm) ** 2).sum()
print(f"By hand: slope = {top:,.0f} / {bottom:,.0f} = {top/bottom:.2f}, start = {ym - top/bottom*xm:.1f}")

leo = model.predict(new_t.reshape(-1, 1))
print(f"Leo's line, average miss: {np.abs(leo - new_c).mean():.0f} cups a day")

for t in [15, 25, 35, 0]:
    print(f"{t} deg C -> line says {a + b*t:.0f} cups")

# Tweak challenge: learn from 5 days instead of 40, or make surprises 40 instead of 12.
