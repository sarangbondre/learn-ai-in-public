# Evaluation and tuning: is my delivery-time model really good, or did it just memorise?
# scikit-learn + NumPy. Run: python notebook.py
import numpy as np
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error as mae

rng = np.random.default_rng(8)
def deliveries(n):              # made-up deliveries that follow a hidden rule, plus everyday surprises
    km = rng.uniform(2, 60, n); stops = rng.integers(1, 11, n)
    hour = rng.integers(8, 21, n); rain = rng.random(n) < 0.2
    rush = np.where((hour >= 9) & (hour <= 11) | (hour >= 17) & (hour <= 19), 20, 0)
    minutes = 2*km + 6*stops + rush + 15*rain + rng.normal(0, 12, n)
    return np.column_stack([km, stops, hour, rain]), minutes

X_learn, y_learn = deliveries(600)      # the past deliveries the model studies
X_check, y_check = deliveries(200)      # held back: used only to pick the setting
X_next,  y_next  = deliveries(1000)     # next month: never seen until the very end

# 1) Turn the one knob: how many questions the model may ask (tree depth)
print(f"{'depth':>5} {'error on studied':>17} {'error on held-back':>19}")
results = {}
for depth in [1, 2, 3, 4, 5, 6, 8, 10, 15, 20]:
    model = DecisionTreeRegressor(max_depth=depth, random_state=0).fit(X_learn, y_learn)
    results[depth] = (mae(y_learn, model.predict(X_learn)), mae(y_check, model.predict(X_check)))
    print(f"{depth:>5} {results[depth][0]:>14.1f} min {results[depth][1]:>16.1f} min")

# 2) The memoriser: the deepest tree looks almost perfect on what it studied
deep = DecisionTreeRegressor(max_depth=20, random_state=0).fit(X_learn, y_learn)
print(f"\nDeepest tree: {mae(y_learn, deep.predict(X_learn)):.1f} min on studied, "
      f"{mae(y_next, deep.predict(X_next)):.1f} min on next month")

# 3) Tuning done right: pick the depth with the lowest HELD-BACK error, then test on next month once
best = min(results, key=lambda d: results[d][1])
tuned = DecisionTreeRegressor(max_depth=best, random_state=0).fit(X_learn, y_learn)
print(f"Tuned tree (depth {best}): {mae(y_next, tuned.predict(X_next)):.1f} min on next month")
km, stops, hour, rain = X_next.T
rule = 2*km + 6*stops + 15*rain + np.where((hour >= 9) & (hour <= 11) | (hour >= 17) & (hour <= 19), 20, 0)
print(f"Best possible, knowing the hidden rule: {mae(y_next, rule):.1f} min (the rest is everyday surprises)")

# 5-MINUTE TWEAK CHALLENGE
# 1. Shrink X_learn to 100 deliveries. Which depth wins now, and why?
# 2. Raise the everyday noise from 12 to 25 minutes. Does the best depth go up or down?
# 3. Give the model 6,000 past deliveries instead of 600. Does the memoriser still do as badly?
