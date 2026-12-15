# Lesson 08 — Evaluation and Tuning

**The question:** Is my model actually good, or did it just memorise?

## 1. The picture: getting ready for a board exam

A student has practice papers, a mock test and the real board exam.

- Practising on the papers is how they learn.
- The mock test tells them whether their study method works, without spending the real exam.
- The board exam is the only score that counts, and you can only sit it once.

A student who memorises every practice paper word for word scores 100% on practice and struggles in the real exam. Models do the same thing. It's called **overfitting**.

## 2. The words, in plain English

| Word | What it really means |
|---|---|
| Error | On average, how far off the model's guesses are. Here, in minutes. |
| Training data (study pile) | The examples the model learns from. The practice papers. |
| Validation data (check pile) | Examples kept aside to choose settings. The mock test. |
| Test data (next month) | Examples kept locked away until the very end, used once. The board exam. |
| Setting / hyperparameter (the knob) | A choice made before learning, like how many questions the model may ask. |
| Tuning | Trying different knob settings and keeping the one that does best on the check pile. |
| Overfitting | Memorising the study pile, surprises included, instead of learning the pattern. |
| Underfitting | Too simple to learn the pattern at all. |
| Decision tree | A model that guesses by asking a chain of yes/no questions, like 20 questions. |

## 3. Where it shows up

Every model anyone trains: delivery-time estimates, demand forecasts, fraud checks, and large language models. Any time someone reports a score, the first question is which data it was measured on.

## 4. Is it done right? A simple rule

**Learn on one pile. Choose on a second. Judge on a third, once.**

- Score measured on the data the model studied → it tells you almost nothing.
- Settings chosen on the same data as the final score → the score is a little too flattering.
- A third pile, untouched until the end → the number you can plan around.

## 5. What the experiment showed (notebook.py)

The model guesses delivery minutes from distance, stops, time of day and rain. 600 deliveries to study, 200 to check, 1,000 from "next month".

| Questions allowed (tree depth) | Error on study pile | Error on check pile |
|---|---|---|
| 1 | 24 min | 24 min |
| 3 | 15 min | 17 min |
| 5 | 12 min | 14 min |
| 8 | 6 min | 16 min |
| 15 | 0 min | 16 min |

- **The memoriser** (20 questions): 0 minutes off on the study pile, about 17 minutes (17.4) on next month.
- **Tuned** (5 questions, chosen on the check pile): about 14 minutes on the check pile, about 15 (15.5) on next month. A little worse, as expected, because the check pile was used to make the choice.
- **Best possible**, knowing the hidden rule exactly: about 9 minutes (9.3). The rest is random surprises nobody can predict.

## 6. The CTO lens

When a team or vendor shows a great score, ask:
1. Was it measured on data the model studied?
2. Which data was used to choose the settings?
3. What does it score on a period it has never seen, like next month?

And ask what the best realistic score is. Chasing zero error on a problem full of random surprises wastes time and leads straight to memorising.

## 7. Common misconception

**"A higher score on our data means a better model."** Only if the data is new to the model. On data it studied, a model can always score perfectly by memorising.

## 8. Connecting the lessons

The error measure here is the same idea as the loss function from Lesson 02. And the "what did the grader see?" question from Lesson 06 returns: a score is only as honest as the data it's measured on. The same trap hits large AI models when test questions leak into their training data.
