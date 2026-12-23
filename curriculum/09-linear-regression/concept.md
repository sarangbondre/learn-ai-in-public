# Linear regression

**One line:** find the straight line that best fits your dots, then use it to guess new ones.

## Key terms
- **Linear**: a straight line.
- **Intercept (starting value)**: where the line is when the input is 0. In the story: −47, a number that only makes sense inside the range of the data.
- **Slope**: how much the line rises for each step of the input. In the story: about 6.25 cups per degree.
- **Residual (miss)**: real answer minus the line's guess, for one dot.
- **Least squares**: square every miss, add them up, and pick the line with the smallest total. Squaring stops ups and downs cancelling and makes big misses count more.
- **Extrapolation**: using the line outside the range of the dots. At 0 °C the line predicts −47 cups. Impossible.

## Formula
predicted y = a + b × x, choosing a and b to minimise Σ (y − predicted y)²

## The experiment (notebook.py)
- 40 made-up café days, 12–38 °C. Hidden rule: −40 + 6 cups per degree + everyday surprises (spread of about 12 cups).
- Maya's gut (always 100): off by 48 cups a day over a 14-day bet.
- Brute force over 3,171 lines: best −41 + 6.0 × temperature.
- Linear regression: −47.0 + 6.25 × temperature; off by 12 cups a day; won 13 of 14 days.
- Knowing the hidden rule exactly: off by about 12 cups a day. That's the floor nobody can beat.

## Tweak challenges
- Learn from only 5 days instead of 40: the line gets wobblier.
- Make surprises 40 cups instead of 12: the line still finds roughly the right tilt, but every guess gets less certain. A line can't predict luck.
- Ask the line about 0 °C: it answers −47. It has never seen a day that cold.

## Why it matters for leaders
A straight line is the baseline. If a complex model can't clearly beat it on new data, the complex model isn't earning its cost.
