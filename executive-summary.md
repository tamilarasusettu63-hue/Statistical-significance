# Executive summary: which differences are real?

**Bottom line:** Four of five checks show real patterns, and one does not. **App version makes no clear difference to spend** (A Rs 1,543 vs B Rs 1,566, p = 0.45), so we should not claim that B is better. The real patterns: **Social-channel customers buy least (18.3% vs 39.4% for Organic)**, **Warehouse Y delivers slower (median 4.2 vs 3.2 days)**, spend is higher in Tier 1 cities, and longer sessions go with slightly higher spend.

## Results
| Test | Question | p-value | Significant? | Effect size | In plain words |
|---|---|---|---|---|---|
| Welch t-test | App A vs B spend | 0.45 | No | d = 0.06 | Difference could be chance |
| One-way ANOVA (+ Tukey) | Spend by city tier | <0.0001 | Yes | eta squared = 0.03 | Tier 1 (Rs 1,626) spends more than Tier 2 (Rs 1,515) and Tier 3 (Rs 1,471); Tier 2 and 3 are not different |
| Chi-square | Purchase by channel | <0.0001 | Yes | Cramer's V = 0.19 | Organic 39.4%, Email 31.7%, Social 18.3% |
| Pearson correlation | Session minutes and spend | <0.0001 | Yes | r = 0.20 | Weak positive link; sessions explain about 4% of spend |
| Mann-Whitney U | Delivery days by warehouse | <0.0001 | Yes | 0.66 | Warehouse Y is slower |

![Tests overview](tests-overview.png)

## Business impact
- **Do not** spend effort rolling out app B for revenue reasons: the data does not show a spend difference.
- The Social channel converts at less than half the rate of Organic. A fixed budget moved from Social to Organic or Email is likely to give more purchases.
- A 1-day slower median delivery at Warehouse Y is worth fixing, since slow delivery can lose repeat customers.

## Limitations and assumptions
- Sample data created for practice.
- "Significant" means unlikely to be chance. It does not say the effect is large: the ANOVA and correlation effects are small (3% and 4% of the variation).
- Correlation and association do not prove cause.
- Five tests were run, so one could look significant by luck. With a stricter cut-off (0.01), the same four tests are still significant.
- Spend was close to normal (Shapiro p above 0.05), so t-test and ANOVA were suitable. Delivery days were not normal, so Mann-Whitney was used.

## Recommendations and next steps
1. Keep testing app B with a bigger sample before deciding (see the A/B test lesson).
2. Review the Social budget and test a better offer there.
3. Investigate why Warehouse Y is slower.
4. Repeat these tests on real data every quarter.
