# Linear Regression, Explained by a Bet Over Iced Coffee

*One straight line against 20 years of gut feel. The simplest idea in AI, in a story anyone can follow.*

[COVER: linear-regression-cover.png]

Maya runs a small café in Melbourne. She has made coffee for twenty years.

Every morning at 6 a.m., she makes one decision: how much iced coffee to prepare. Her rule never changes. **100 iced coffees. Every day.**

On cold days, many are left over, and she throws them away. On hot days, they are all gone by lunch, and customers walk next door.

Leo, her new barista, has an idea.

"I bet one simple straight line can guess better than you," he says.

Maya laughs. "Twenty years, Leo. My gut knows this café."

"Two weeks. Whoever is closer wins the day. Loser cleans the coffee machine for a month."

They shake hands.

---

**Step 1: turn the past into dots**

That night, Leo looks at the last 40 days. For each day he writes down two things: how hot the morning was, and how many iced coffees they sold.

Each day becomes one dot on a chart. The pattern is clear: **hotter days sell more coffee.** The dots climb from left to right.

[IMAGE: 1-the-dots.png]

**Step 2: see why the old rule fails**

Maya's rule is a line too, a flat one. It says 100 no matter the weather. It is too high on cool days and far too low on hot ones.

[IMAGE: 2-maya-flat-line.png]

Leo needs a line that goes up with the dots. But which one?

**Step 3: pick the line with the smallest misses**

For every dot, Leo measures how far it is from the line. That gap is a **miss**. The best line is the one whose misses are smallest overall. (Technically, you square each miss and add them up, so big misses count extra. That's why the method is called *least squares*.)

The computer finds that line in a blink:

**cups = −47 + 6.25 × temperature**

In plain words: **one degree hotter means about six more iced coffees.**

---

**The bet**

For two weeks, Maya writes 100 every morning. Leo checks the temperature and reads his line.

- Maya's guesses were off by about **50 cups a day**.
- Leo's line was off by about **12 cups a day**.
- **Leo won 13 days out of 14.**

The one day he lost? A sudden afternoon storm. The line knows temperature, not storms.

[IMAGE: 4-the-bet.png]

**One warning.** Ask Leo's line about a freezing 0° morning and it says **minus 47 cups**. Impossible. The line never saw a day that cold. **A line is only trustworthy where you have data.**

---

**Why a CTO cares about a straight line**

This is linear regression: draw the straight line that fits your data best, and use it to guess new cases. It's the simplest model in AI, and still one of the most used, for forecasting demand, setting prices and planning stock.

It's also my first question before any team builds something fancy: **can it beat a straight line?** If a complex model can't clearly beat this on new data, it isn't earning its cost.

Most "we need AI" conversations should start here. Many can end here too.

---

**Want more?**

- 🎥 Watch the 3-minute story: STORY-VIDEO-YOUTUBE-LINK
- 🧮 Watch the maths, step by step (just + − × ÷): MATHS-VIDEO-YOUTUBE-LINK
- 📖 Full article with every calculation and all 40 days of data: SUBSTACK-ARTICLE-LINK
- 💻 Run the experiment yourself: https://github.com/sarangbondre/learn-ai-in-public/tree/main/curriculum/09-linear-regression

**Where in your business is a decision still made by "the way we've always done it"? Tell me in the comments.**
