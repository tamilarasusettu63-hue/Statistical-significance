# Statistical significance: choosing the right test

## What I did
Used Python (scipy) on 600 sample customers to answer 5 business questions with 5 different tests: Welch t-test, one-way ANOVA with Tukey post-hoc, chi-square, Pearson correlation and Mann-Whitney U. For each test I checked the assumptions (Shapiro, Levene, expected counts), reported the p-value and an effect size, and wrote what it means in plain English. I also made a test-chooser table and an executive summary with the answer first (BLUF).

## Files
- `customers.csv` the data (sample)
- `analysis.py` the code, `results.txt` and `results.csv` the outputs
- `tests-overview.png` the charts
- `test-chooser.md` which test to use when
- `executive-summary.md` the summary for decision makers
- `screenshots/` my screenshots

## How to run
`pip install -r requirements.txt` then `python analysis.py`

## Choices I made
(explain in your own words: why each test was chosen, why Mann-Whitney for delivery days, why I reported effect sizes, why I mentioned running 5 tests)

## One thing I would do differently
(write one thing in your own words)
