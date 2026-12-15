# Which test should I use?

| My question | Data | Test | Check first | If assumption fails |
|---|---|---|---|---|
| Do 2 groups have different averages? | Numbers, 2 groups | t-test (Welch) | Roughly normal, no big outliers | Mann-Whitney U |
| Do 3 or more groups have different averages? | Numbers, 3+ groups | ANOVA, then Tukey post-hoc | Roughly normal, similar spread (Levene) | Kruskal-Wallis |
| Are two categories linked? | Category and category | Chi-square | Expected counts of 5 or more | Fisher's exact test (2x2) |
| Are two numbers related? | Number and number | Pearson correlation | Straight-line pattern, no big outliers | Spearman |

Always report the p-value **and** the effect size, and say what it means in business words.
