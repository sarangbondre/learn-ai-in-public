# Linear Regression, Explained by a Bet Over Iced Coffee

[COVER: linear-regression-cover.png]

**Linear regression** is the simplest model in all of AI, and one of the most used. It sounds like a scary maths term, but it's really just a straight line drawn very carefully. Here's a story to show you how it works. The people are made up, but every number comes from a real experiment I ran on my computer.

Prefer to watch? Here's the story in under 3 minutes:

STORY-VIDEO-YOUTUBE-LINK

---

Maya runs a small café on a busy corner in Melbourne. She has made coffee for twenty years.

Every morning at 6 a.m., before the doors open, she makes one big decision: **how much iced coffee to prepare.** Cold brew takes hours to make, so she can't just make more at lunch.

Her rule is simple: **prepare enough for 100 iced coffees. Every day.**

Some days it works. On many days, it doesn't.

On cool days, she pours leftover cold brew down the sink. On hot days, she runs out by 2 p.m., and people walk next door.

---

Leo is her new barista. He's quiet, and he takes a night class in data.

One morning, while they're stacking cups, he says, "Maya, I think I can guess the number better than 100."

Maya laughs. "Twenty years, Leo. My gut knows this café."

"Then let's bet," says Leo. "Two weeks. Every morning, we each write down a number. Whoever is closer to what we actually sell wins the day."

"And the loser?"

"Cleans the coffee machine for a month."

They shake hands.

---

That night, Leo opens the café's sales records. For the **last 40 days**, he writes down two things:

- The **temperature** that morning, in degrees Celsius.
- How many **iced coffees** were sold that day.

Then he draws a picture. Each day becomes a dot. **Temperature goes along the bottom. Cups sold go up the side.**

The dots tell a clear story. On a cool 15° day, the café sold about 50 iced coffees. On a hot 37° day, about 180. The dots climb from left to right, not in a perfect row, because every day has its own surprises, but clearly leaning upward together.

[IMAGE 1: 1-the-dots.png]
*Each dot is one day: the morning temperature, and how many iced coffees sold.*

---

Then Leo draws Maya's rule on the same picture.

"Always 100" is a line too: a **flat** one. It doesn't care about the weather at all.

And now he can see the problem:

- On **cool days**, the flat line sits **above** the dots. Too much coffee. That's the cold brew going down the sink.
- On **hot days**, the flat line sits far **below** the dots. Not enough. That's customers walking next door.

What Leo needs is a line that **tilts**: low on cool days, high on hot days.

[IMAGE 2: 2-maya-flat-line.png]
*"Always 100" is too high on cool days and far too low on hot ones.*

---

But which tilted line is the best one? You could draw hundreds.

Here's the clever trick. For every dot, Leo measures **how far it is from the line**, straight up or down. That gap is the **miss**: how wrong the line would have been on that day.

Some dots sit above the line and some below. If he just added the misses, the ups and downs would cancel out, and a terrible line could look perfect. So he does one more thing: he **multiplies each miss by itself**. This is called **squaring**.

Squaring does two useful things:

1. Every miss becomes a positive number, so nothing cancels out.
2. Big misses count much more than small ones. A miss of 2 becomes 4, but a miss of 10 becomes 100.

Add up all the squared misses, and you get one score for the line. **The best line is the one with the smallest score.**

[IMAGE 3: 3-misses-and-squares.png]
*Each grey square is one squared miss. The best line makes their total as small as possible.*

---

First, Leo tries it the slow way. He asks his laptop to test **3,171 different lines**, every combination of where the line starts and how steeply it climbs, and score each one.

The winner: **start at −41, then add 6 cups for every degree.**

Then he uses the proper tool, **linear regression**. Instead of trying lines one by one, it uses a neat bit of maths to land on the exact best line in one step.

Its answer: **start at −47, then add 6.25 cups for every degree.** Almost the same as the slow way, just more precise. (If you'd like to see that maths worked out step by step with Leo's real numbers, it's near the end of this article.)



In plain words: **every extra degree sells about 6 more iced coffees.**

So for tomorrow:

- **15° morning:** about 47 cups
- **25° morning:** about 109 cups
- **35° morning:** about 172 cups

---

The two weeks begin.

Each morning, Maya writes **100**. Leo checks the weather, reads his line, and writes his number.

On a 13° morning, Maya says 100 and Leo says 34. They sell **55**.
On a 38° scorcher, Maya says 100 and Leo says 190. They sell **175**.

After 14 days, they add it up:

- **Maya's gut** was off by **about 50 cups a day** on average (48 exactly).
- **Leo's line** was off by **about 12 cups a day**.

Leo won **13 of the 14 days.**

The one day Maya won? A 28° morning that turned into a stormy afternoon. Leo's line said 128. They sold 105. Maya's 100 was closer. The line knows temperature, not storms.

[IMAGE 4: 4-the-bet.png]
*Leo's line follows the real sales. Maya's 100 only gets close on one day.*

---

Could Leo ever have been perfect? No.

In my experiment I know the hidden rule behind every day, because I wrote it. Even someone who knew that exact rule would still be off by **about 12 cups a day**, because nobody can predict a bus full of tourists or a sudden storm.

Leo's line, learned from just 40 old days, matched that. It was as good as anyone could be.

---

There's one more thing Leo notices, and it's important.

His line starts at **−47**. Ask it about a freezing 0° morning, and it says the café will sell **minus 47 iced coffees**. That's impossible.

The line isn't broken. It just never saw a day colder than 12°. All its dots were between 12° and 38°.

**A line is trustworthy where the dots are, and only guessing everywhere else.**

[IMAGE 5: 5-only-where-the-dots-are.png]
*Outside the dots, the line keeps going, even when the answer makes no sense.*

---

Maya cleans the coffee machine for a month. She grumbles, but she also starts checking the weather at 6 a.m.

---

## So, what is linear regression?

Now that you've followed Leo, the big words are easy.

**Linear regression means finding the straight line that best fits your dots, so you can use it to guess new ones.** "Linear" just means *straight line*.

Every straight line is described by two numbers:

- **The starting value**: where the line is when the input is zero. For Leo, −47. Experts call it the *intercept*.
- **The slope**: how much the line goes up for each step to the right. For Leo, about 6 cups per degree.

The **miss** for each dot is the gap between the real answer and the line's guess. Experts call it the *error* or the *residual*.

"Best" means the line whose squared misses add up to the smallest number. That's why this method is also called **least squares**.

**And here's the whole idea in one line of maths:**

> **predicted cups = starting value + slope × temperature**
>
> For Leo: cups = −47 + 6.25 × temperature

And "best line" means: make the total of **(real cups − predicted cups)²** across all the days as small as possible.

That's it. Draw the dots, find the line that misses them least, and only trust it where you have dots.

This little idea is everywhere: forecasting sales, setting prices, planning stock. Even giant AI models are built from millions of small line-like pieces. It's also the first thing a good team should try, because if a fancy model can't beat a straight line, it isn't worth the fuss.

Want to try Leo's experiment yourself? [Run it in your browser, no setup needed](https://colab.research.google.com/github/sarangbondre/learn-ai-in-public/blob/main/curriculum/09-linear-regression/notebook.ipynb), or see the code on [GitHub](https://github.com/sarangbondre/learn-ai-in-public/tree/main/curriculum/09-linear-regression).

---

## For the curious: the maths, step by step

You can also watch these steps worked out in a short video:

MATHS-VIDEO-YOUTUBE-LINK

Here is that "neat bit of maths", worked out with Leo's real numbers. All 40 days are at the end of this article, so you can check every step yourself.

### Recipe 1: the slope

**Step 1. Find the average day.**

Add up all 40 temperatures: 32 + 28 + 30 + 14 + … = 997

Average temperature = 997 ÷ 40 = **24.9°**

Add up all 40 cup counts: 154 + 140 + 136 + 54 + … = 4,347

Average cups = 4,347 ÷ 40 = **108.7**

**Step 2. For each day, find two gaps: how far it was from the average.**

Day 1 was 32° and sold 154 cups.

Temperature gap = 32 − 24.9 = **7.1**

Cups gap = 154 − 108.7 = **45.3**

**Step 3. Multiply the two gaps. Then square the temperature gap.**

Multiply: 7.1 × 45.3 = **321.63**

Square: 7.1 × 7.1 = **50.41**

Now a cool day. Day 4 was 14° and sold only 54 cups.

Temperature gap = 14 − 24.9 = **−10.9**

Cups gap = 54 − 108.7 = **−54.7**

Multiply: (−10.9) × (−54.7) = **+596.23** (a minus times a minus makes a plus)

Square: (−10.9) × (−10.9) = **118.81**

Notice that both days gave a positive answer. A hot day with lots of cups and a cool day with few cups are saying the same thing: **temperature and cups go up and down together.**

**Step 4. Do the same for all 40 days, and add up each column.**

[IMAGE 6: 6-recipe-worked-out.png]
*Days 1 to 5 worked out in full. The other 35 days follow exactly the same steps.*

Total of the multiplied gaps = **12,859.0**

Total of the squared temperature gaps = **2,058.8**

**Step 5. Divide.**

slope = 12,859.0 ÷ 2,058.8 ≈ **6.25**

So every extra degree adds about 6.25 cups.

### Recipe 2: the starting value

The best line always passes through the average day: 24.9° and 108.7 cups. So:

starting value = average cups − (slope × average temperature)

= 108.7 − (6.25 × 24.9)

= 108.7 − 155.6

= −46.9, which is about **−47**

(The computer gets exactly −47.0, because it doesn't round the numbers along the way.)

[IMAGE 7: 7-the-formula.png]
*The same two recipes, the way a maths textbook writes them.*

That's exactly the line the computer found: **cups = −47 + 6.25 × temperature.**

---

## Leo's notebook: all 40 days

[IMAGE 8: 8-leo-40-days.png]
*Every day Leo used, so you can redo the maths yourself.*

You can also [download the 40 days as a spreadsheet file](https://github.com/sarangbondre/learn-ai-in-public/blob/main/curriculum/09-linear-regression/leo-40-days.csv).
