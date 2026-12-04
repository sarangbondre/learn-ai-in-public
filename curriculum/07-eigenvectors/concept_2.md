# Lesson 07 — Eigenvectors and Eigenvalues

**The question:** If you apply the same change again and again, where do things end up, and how fast?

## 1. The picture: a spinning globe

Spin a globe and every city moves, except two points: the North and South Poles. They lie on the axis, and the spin leaves them where they are.

Now picture stretching a rubber sheet with arrows drawn on it. Most arrows get turned *and* stretched. But a few special arrows only get longer or shorter, without turning at all.

Those special directions are **eigenvectors**. How much each one stretches or shrinks is its **eigenvalue**. ("Eigen" is German for "own": a change's *own* directions.)

## 2. The words, in plain English

| Word | What it really means |
|---|---|
| Vector | A list of numbers. Here: how many trucks are at each hub. |
| Matrix | A table of numbers that turns one list into another. Here: tomorrow's truck count from today's. |
| Eigenvector | A direction the matrix doesn't turn, only stretches or shrinks. Here: the mix of trucks the fleet settles into. |
| Eigenvalue | How much an eigenvector stretches (above 1), stays the same (exactly 1) or shrinks (below 1) each time the change is applied. |
| Steady state | The pattern that stops changing once you keep repeating the same step. |
| Power iteration | Finding the main eigenvector by simply repeating the change many times, like the experiment does. |

## 3. Where it shows up

- **Operations:** where a fleet, inventory or workload settles, and how fast it recovers from a shock.
- **PCA (principal component analysis):** finds the few directions that explain most of the variation in messy data, so you can compress 50 measurements down to 2 or 3.
- **PageRank:** Google's original ranking was the eigenvector of the web's links.
- **AI training:** repeatedly multiplying by numbers bigger than 1 makes values explode; smaller than 1 makes them fade away. That's the "exploding and vanishing gradients" problem in neural networks.

## 4. Is it the right tool? A simple rule

**Use it when the same step repeats and you care where things end up or how fast they settle.**

- Daily movements that follow a stable pattern → eigenvectors tell you the long-run picture.
- Lots of correlated measurements → PCA, built on eigenvectors, finds what really matters.
- Patterns that change every day, or one-off events → it won't help; simulate instead.

## 5. What the experiment showed (notebook.py)

100 trucks move between Pune, Mumbai, Nagpur and Delhi each night in a fixed pattern. Start: all 100 stuck in Nagpur.

| Day | Pune | Mumbai | Nagpur | Delhi |
|---|---|---|---|---|
| 1 | 20 | 10 | 60 | 10 |
| 5 | 30 | 28 | 25 | 17 |
| 10 and after | 30 | 30 | 23 | 17 |

- **The settled mix is the eigenvector** with eigenvalue 1. Starting from Delhi instead gives the same mix.
- **The other eigenvalues were 0.5, 0.4 and 0.2.** The biggest of those, 0.5, means the leftover disruption halves every day: recovery in about a week (7 days).
- **Make Nagpur hold trucks longer** (85% stay overnight instead of 60%): that eigenvalue rises to 0.74, recovery takes about two weeks (15 days), and Nagpur now holds nearly half the fleet (45%) instead of under a quarter (23%).

## 6. The CTO lens

Most networks discover their bottleneck during a crisis. If you can write down how things move each day (trucks, stock, tickets between teams), two numbers tell you in advance where load will pile up and how long disruptions will linger. The hub, team or system that holds things longest sets the recovery speed for everyone.

## 7. Common misconception

**"It's only for mathematicians."** You never need to calculate eigenvalues by hand. One line of NumPy (`np.linalg.eig`) does it. What matters is knowing which question it answers.

## 8. Connecting the lessons

In Lesson 01, the model's error exploded when the step size was too big. That's the eigenvalue idea: repeat a step that multiplies by more than 1 and things grow without limit.
