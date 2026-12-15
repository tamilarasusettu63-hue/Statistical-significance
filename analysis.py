import numpy as np, pandas as pd
from scipy import stats
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("customers.csv")
ALPHA = 0.05
rows, log = [], []
def note(s): log.append(s); print(s)
def add(test, question, stat, p, effect_name, effect, reading):
    rows.append(dict(test=test, question=question, statistic=round(stat, 3), p_value=round(p, 4), p_text=("<0.0001" if p < 0.0001 else f"{p:.4f}"),
                     significant_at_5pct="YES" if p < ALPHA else "NO", effect_size=f"{effect_name} = {effect:.2f}", plain_english=reading))

# 1. t-test (Welch): spend, app A vs B ------------------------------------------------
a, b = df[df.app_version == "A"].spend_inr, df[df.app_version == "B"].spend_inr
note(f"Check normality (Shapiro) spend A p={stats.shapiro(a).pvalue:.3f}, B p={stats.shapiro(b).pvalue:.3f}; equal variance (Levene) p={stats.levene(a, b).pvalue:.3f}")
t, p = stats.ttest_ind(a, b, equal_var=False)
sp = np.sqrt((a.var() + b.var()) / 2); d = (b.mean() - a.mean()) / sp
add("Welch t-test", "Do app A and app B users spend different amounts?", t, p, "Cohen's d", d,
    f"Mean spend A Rs {a.mean():,.0f}, B Rs {b.mean():,.0f}. " + ("Difference is unlikely to be chance." if p < ALPHA else "Difference could be chance."))

# 2. ANOVA: spend across city tiers -------------------------------------------------
g = [df[df.city_tier == t].spend_inr for t in ["Tier 1", "Tier 2", "Tier 3"]]
note(f"Levene across tiers p={stats.levene(*g).pvalue:.3f}")
F, p = stats.f_oneway(*g)
grand = df.spend_inr.mean(); ssb = sum(len(x) * (x.mean() - grand) ** 2 for x in g); sst = ((df.spend_inr - grand) ** 2).sum(); eta2 = ssb / sst
tk = stats.tukey_hsd(*g); names = ["Tier 1", "Tier 2", "Tier 3"]
pairs = [f"{names[i]} vs {names[j]} p={tk.pvalue[i][j]:.3f}" for i in range(3) for j in range(i + 1, 3)]
note("Tukey post-hoc: " + "; ".join(pairs))
add("One-way ANOVA", "Does spend differ across the 3 city tiers?", F, p, "eta squared", eta2,
    "Means: " + ", ".join(f"{n} Rs {x.mean():,.0f}" for n, x in zip(names, g)) + ". " + ("At least one tier differs." if p < ALPHA else "No clear difference."))

# 3. Chi-square: purchased vs channel ----------------------------------------------
ct = pd.crosstab(df.channel, df.purchased); chi, p, dof, exp = stats.chi2_contingency(ct)
v = np.sqrt(chi / (ct.values.sum() * (min(ct.shape) - 1)))
note(f"Smallest expected count = {exp.min():.1f} (should be 5 or more)")
rate = (ct["Yes"] / ct.sum(axis=1) * 100).round(1)
add("Chi-square", "Is purchase (yes/no) linked to the channel?", chi, p, "Cramer's V", v,
    "Purchase rate: " + ", ".join(f"{k} {x}%" for k, x in rate.items()) + ". " + ("Channel and purchase are linked." if p < ALPHA else "No link found."))

# 4. Correlation: session minutes vs spend ------------------------------------------
r, p = stats.pearsonr(df.session_minutes, df.spend_inr); rho, p_s = stats.spearmanr(df.session_minutes, df.spend_inr)
note(f"Spearman check rho={rho:.2f}, p={p_s:.4g}")
add("Pearson correlation", "Do longer sessions go with higher spend?", r, p, "r", r,
    f"r = {r:.2f}: " + ("a weak positive link." if p < ALPHA else "no clear link.") + f" r squared = {r*r:.2f}, so sessions explain about {r*r*100:.0f}% of the variation in spend.")

# 5. Mann-Whitney: delivery days, warehouse X vs Y ------------------------------------
x, y = df[df.warehouse == "Warehouse X"].delivery_days, df[df.warehouse == "Warehouse Y"].delivery_days
note(f"Shapiro delivery days X p={stats.shapiro(x).pvalue:.4f}, Y p={stats.shapiro(y).pvalue:.4f} (below 0.05 = not normal, so use Mann-Whitney)")
U, p = stats.mannwhitneyu(x, y, alternative="two-sided"); cles = U / (len(x) * len(y))
add("Mann-Whitney U", "Is delivery time different between warehouses?", U, p, "P(X faster than Y)", 1 - cles,
    f"Median days: X {x.median():.1f}, Y {y.median():.1f}. " + ("Warehouse Y is slower." if p < ALPHA and y.median() > x.median() else "No clear difference."))

res = pd.DataFrame(rows); res.to_csv("results.csv", index=False)
bon = ALPHA / len(res)
txt = "STATISTICAL TESTS (alpha = 0.05)\n\n" + "\n".join(log) + "\n\n" + res.drop(columns=["plain_english","p_value"]).to_string(index=False) + "\n\n" + "\n".join(f"- {r.test}: {r.plain_english}" for r in res.itertuples())
txt += f"\n\nWith 5 tests, a stricter cut-off (Bonferroni) is {bon:.3f}. Tests still significant: " + ", ".join(res[res.p_value < bon].test) + "\n"
open("results.txt", "w").write(txt)

# ---- one figure with 5 panels ----
fig, ax = plt.subplots(2, 3, figsize=(14, 8)); ax = ax.ravel(); G, GR = "#059669", "#9ca3af"
ax[0].boxplot([a, b], tick_labels=["App A", "App B"], patch_artist=True, boxprops=dict(facecolor=GR)); ax[0].set_title(f"t-test: spend (p = {res.p_text[0]})")
ax[1].boxplot(g, tick_labels=names, patch_artist=True, boxprops=dict(facecolor=G)); ax[1].set_title(f"ANOVA: spend by tier (p {"=" if res.p_text[1][0]!="<" else ""} {res.p_text[1]})")
rate.plot.bar(ax=ax[2], color=G, rot=0); ax[2].set_title(f"Chi-square: purchase rate % (p {"=" if res.p_text[2][0]!="<" else ""} {res.p_text[2]})"); ax[2].set_xlabel("")
ax[3].scatter(df.session_minutes, df.spend_inr, s=8, alpha=.5, color=G); ax[3].set_title(f"Correlation: r = {r:.2f} (p < 0.0001)"); ax[3].set_xlabel("Session minutes")
ax[4].boxplot([x, y], tick_labels=["Warehouse X", "Warehouse Y"], patch_artist=True, boxprops=dict(facecolor=GR)); ax[4].set_title(f"Mann-Whitney: delivery days (p {"=" if res.p_text[4][0]!="<" else ""} {res.p_text[4]})")
ax[5].axis("off"); ax[5].text(0, .5, "Green = significant\nGrey = not significant" if False else "Rule: p below 0.05 = unlikely\nto be chance.\nAlways check the effect size too.", fontsize=13, va="center")
for a_ in ax[:5]: a_.spines[["top", "right"]].set_visible(False)
plt.tight_layout(); plt.savefig("tests-overview.png", dpi=110)
print("\n" + res.drop(columns=["plain_english","p_value"]).to_string(index=False)); print("Bonferroni significant:", list(res[res.p_value < bon].test))
