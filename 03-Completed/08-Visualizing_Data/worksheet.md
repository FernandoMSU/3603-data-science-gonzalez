# 📝 Worksheet: 08 - Visualizing Data

Use this worksheet to reinforce object-oriented Matplotlib, pandas plotting, Seaborn, and chart design. Each section ends with an **🤖 Explain It** prompt. Write your explanation in your own words, then (optionally) paste it into an AI tutor and ask it to point out anything you got wrong or left out.

---

## 🖼️ Section 1: Matplotlib, Object-Oriented

1. What's the difference between `plt.title('X')` and `ax.set_title('X')`? When does the difference matter?  
   `Answer:` *plt.title targets current axes; ax.set_title targets a specific panel.*

2. You're comparing three histograms in a 1 × 3 figure. Name two settings that make the panels fair to compare.  
   `Answer:` *Shared axes and identical bin edges.*

---

### ✏️ Task: A Reusable Chart Function

```python
# Write plot_distribution(ax, series, title, unit) that draws a histogram on ax,
# marks the mean and median with vertical lines, and labels everything.
# Use it to build a 2 x 2 figure of Titanic Age, Fare (log scale!), SibSp, and Parch.
# Save the figure with fig.savefig().

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import seaborn as sns
titanic=pd.read_csv('titanic.csv')
def plot_distribution(ax,series,title,unit,log=False):
    v=series.dropna()
    if log: v=v[v>0]
    ax.hist(v,bins=np.geomspace(v.min(),v.max(),25) if log else 25)
    ax.axvline(v.mean(),label='Mean',color='red')
    ax.axvline(v.median(),label='Median',color='black')
    if log: ax.set_xscale('log')
    ax.set(title=title,xlabel=unit,ylabel='Count'); ax.legend()
fig,axes=plt.subplots(2,2,sharey=True,layout='constrained')
for ax,c,u in zip(axes.flat,['Age','Fare','SibSp','Parch'],['Years','£','Count','Count']):
    plot_distribution(ax,titanic[c],c,u,c=='Fare')
fig.savefig('worksheet_distributions.png'); plt.show()
```

### 🤖 Explain It

In your own words: why is a function that takes an `ax` argument more useful than a function that calls `plt.` directly?

*An ax argument lets the same function draw on any panel without relying on global state.*

---

## 🐼 Section 2: Plotting with Pandas

3. When you call `.plot.bar()` on a DataFrame, what does the index become, and what do the columns become?  
   `Answer:` *Index becomes category labels; columns become bar series.*

4. Give one example of wide data and the same data in long form.  
   `Answer:` *Wide: class, female, male; long: class, sex, survival_rate.*

---

### ✏️ Task: Summary Table to Chart

```python
# Using pokemon.csv:
# 1. Build a crosstab of Generation vs. Legendary, normalized by row.
# 2. Plot it as a 100% stacked bar chart with a percent-formatted axis.
# 3. Melt the (un-normalized) crosstab into long form with columns Generation, Legendary, count.

poke=pd.read_csv('pokemon.csv')
counts=pd.crosstab(poke.Generation,poke.Legendary)
ax=pd.crosstab(poke.Generation,poke.Legendary,normalize='index').plot.bar(stacked=True)
ax.yaxis.set_major_formatter(PercentFormatter(1)); plt.show()
long=counts.reset_index().melt(id_vars='Generation',var_name='Legendary',value_name='count')
print(long)
```

### 🤖 Explain It

In your own words: when would you plot with pandas `.plot`, and when would you switch to Seaborn?

*Pandas is convenient for summary tables; Seaborn maps long-form variables to statistical charts.*

---

## 🌊 Section 3: Seaborn Distributions

5. Why can a histogram with `hue` and raw counts be misleading when the groups are very different sizes? What's the fix?  
   `Answer:` *Large groups dominate counts; use stat="percent", common_norm=False.*

6. Explain how a box plot's whiskers and dots connect to the 1.5 × IQR rule from Module 07.  
   `Answer:` *Whiskers end at extreme observations within 1.5 IQR fences; dots lie outside.*

---

### ✏️ Task: Compare Distributions Four Ways

```python
# Using penguins.csv, for flipper_length_mm by species, make a 2 x 2 figure:
# a step histogram with hue, a KDE with hue, a box plot, and a violin plot.
# Use the same species order and the same colors in every panel.

penguins=pd.read_csv('penguins.csv')
order=['Adelie','Chinstrap','Gentoo']; palette=dict(zip(order,sns.color_palette('colorblind',3)))
fig,axes=plt.subplots(2,2,figsize=(12,8),layout='constrained')
for ax,fn in zip(axes[0],[sns.histplot,sns.kdeplot]):
    kw={'element':'step'} if fn==sns.histplot else {}
    fn(data=penguins,x='flipper_length_mm',hue='species',hue_order=order,palette=palette,ax=ax,**kw)
for ax,fn in zip(axes[1],[sns.boxplot,sns.violinplot]):
    fn(data=penguins,x='species',y='flipper_length_mm',hue='species',order=order,palette=palette,legend=False,ax=ax)
plt.show()
```

### 🤖 Explain It

In your own words: the overall penguin body-mass histogram looked like one lumpy pile, and its skew was only 0.47. What did coloring by species reveal, and why couldn't the skew statistic reveal it?

*Species colors reveal heavier Gentoo penguins and overlapping other species; skew cannot identify mixtures.*

---

## 🔍 Section 4: Seaborn Relationships and Categories

7. What do the error bars on a default `sns.barplot()` mean? How would `errorbar='sd'` change them?  
   `Answer:` *Default is 95% CI for mean; SD shows individual spread.*

8. Why should you color a scatter plot by group before adding a trend line?  
   `Answer:` *Groups can have different trends or reverse the pooled trend.*

---

### ✏️ Task: Reveal the Paradox

```python
# Using penguins.csv:
# 1. Draw one regplot of bill_length_mm vs. bill_depth_mm for all penguins.
# 2. Draw one regplot per species on a second panel, with r in each label.
# 3. Give each panel a title that states what it shows.

fig,axes=plt.subplots(1,2,sharex=True,sharey=True,figsize=(12,5))
x,y='bill_length_mm','bill_depth_mm'
sns.regplot(data=penguins,x=x,y=y,ax=axes[0]); axes[0].set_title('Combined trend slopes down')
for species,g in penguins.groupby('species'):
    sns.regplot(data=g,x=x,y=y,ax=axes[1],color=palette[species],label=f'{species}: r={g[x].corr(g[y]):.2f}')
axes[1].set_title('Within species trends slope up'); axes[1].legend(); plt.show()
```

### 🤖 Explain It

In your own words: explain Simpson's paradox to someone who has never heard of it, using your chart from the task above.

*The overall slope is negative because species differ, even though each species has a positive slope.*

---

## 🗣️ Section 5: Choosing and Telling

9. Name three things a bar chart's y-axis can do to mislead a reader.  
   `Answer:` *Truncate baseline, reverse scale, or use inconsistent scales across panels.*

10. What's the difference between a descriptive title and a finding title? Write one of each for the same chart.  
    `Answer:` *Descriptive: Mean mass by species. Finding: Gentoo penguins are heaviest.*

---

### ✏️ Task: Makeover

```python
# Start with: titanic.groupby('Embarked')['Fare'].mean().plot.bar()
# Redesign it with the notebook 05 checklist: the right statistic for skewed data,
# readable port names, sorted bars, a highlight color, bar labels, and a finding title.
# Save the before and after versions.

ax=titanic.groupby('Embarked').Fare.mean().plot.bar(); ax.figure.savefig('worksheet_before.png'); plt.show()
m=titanic.assign(port=titanic.Embarked.map({'C':'Cherbourg','Q':'Queenstown','S':'Southampton'})).groupby('port').Fare.median().sort_values()
ax=m.plot.barh(color=['tab:orange' if i==m.idxmax() else 'lightgray' for i in m.index]); ax.bar_label(ax.containers[0],fmt='%.2f'); ax.set(title=f'{m.idxmax()} has the highest median fare',xlabel='Median fare (£)',xlim=(0,m.max()*1.2)); ax.figure.savefig('worksheet_after.png',bbox_inches='tight'); plt.show()
```

### 🤖 Explain It

In your own words: what's the difference between a chart made for exploration and a chart made for communication? Why do they need different amounts of polish?

*Exploration prioritizes speed and discovery; communication needs clear labels, scales and a focused finding.*

---

## 🧾 Submit Checklist

- [ ] I built a multi-panel Matplotlib figure with `fig, ax`, shared axes, and `fig.savefig()`.
- [ ] I used a log scale, a reference line, and a tick formatter where they helped.
- [ ] I turned a pandas summary table into a chart, and reshaped data between wide and long.
- [ ] I compared distributions across groups fairly (`common_norm=False`, shared axes, sample sizes).
- [ ] I showed a relationship with a scatter plot colored by group, and explained my error bars.
- [ ] I redesigned a default chart using the checklist, with a finding title.
- [ ] I completed the "Explain It" prompts in my own words.
