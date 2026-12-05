# 📝 Quiz: 08 - Visualizing Data

36 questions covering object-oriented Matplotlib, plotting with pandas, Seaborn distributions, Seaborn relationships and categories, and choosing and designing charts. Mix of multiple choice, true/false, code-tracing, and short answer.

Try every question on your own first. The Answer Key is at the bottom, no peeking. If you're using an AI tutor, paste in *your answer* and ask it to check your reasoning rather than asking it to solve the question first.

---

## Section A — Matplotlib, Object-Oriented

**1.** (Short Answer) In `fig, ax = plt.subplots()`, what's the difference between `fig` and `ax`?

**Answer:** Figure is the whole canvas; axes is one chart.

**2.** (Short Answer) Why does the object-oriented style scale better than `plt.title()`/`plt.xlabel()` calls when a figure has several charts?

**Answer:** Explicit axes target the intended panel.

**3.** (Code Tracing) How many axes does this create, and how do you reach the bottom-right one?
```python
fig, axes = plt.subplots(2, 3)
```

**Answer:** Six; axes[1, 2].

**4.** (Short Answer) What does `sharey=True` do, and why does it matter when comparing panels?

**Answer:** Shares the y scale so heights are comparable.

**5.** (Short Answer) When is a log-scale axis a good idea? What value can't it show?

**Answer:** For positive values spanning orders of magnitude; zero cannot be shown.

**6.** (Multiple Choice) Which formatter displays `0.25` on an axis as `25%`?
A) `StrMethodFormatter('{x:.0%}')`  B) `PercentFormatter(xmax=1)`  C) `PercentFormatter(xmax=100)`  D) `ax.set(percent=True)`

**Answer:** B (A also formats a fraction as a percentage).

**7.** (Short Answer) Why should you call `fig.savefig()` before `plt.show()`, and why `plt.close(fig)` inside a loop?

**Answer:** Save before display can clear the figure; close to release memory.

**8.** (Short Answer) In `ax.annotate('Peak', xy=(5, 10), xytext=(7, 12), arrowprops=...)`, what do `xy` and `xytext` each mean?

**Answer:** xy is the point; xytext is the label position.


---

## Section B — Plotting with Pandas

**9.** (Short Answer) When pandas plots a DataFrame, what becomes the x-axis, and what becomes each line or set of bars?

**Answer:** Index is x; columns are series.

**10.** (Code Tracing) What kind of chart does this draw, and what are the bar labels?
```python
titanic['Embarked'].value_counts().plot.barh()
```

**Answer:** Horizontal count bars labeled C, Q, S.

**11.** (Short Answer) You plot a `pivot_table` with classes as the index and sexes as the columns. How do you switch the chart to group by sex instead?

**Answer:** Transpose the table with .T.

**12.** (Short Answer) What does a 100% stacked bar chart show, and which `crosstab` argument produces the right table for it?

**Answer:** Within-group proportions; normalize="index".

**13.** (Short Answer) What's the difference between wide and long data? Which does pandas `.plot` expect, and which does Seaborn expect?

**Answer:** Wide has separate columns for groups; long has one value and group column. Pandas commonly uses wide, Seaborn long.

**14.** (Short Answer) Should you sort the bars of an ordinal category (like ticket class) by value? Why or why not?

**Answer:** No; preserve meaningful ordinal order.


---

## Section C — Seaborn: Distributions

**15.** (Short Answer) What's the difference between an axes-level and a figure-level Seaborn function? Give one example of each.

**Answer:** Axes-level draws on an ax (histplot); figure-level manages a figure (displot).

**16.** (Short Answer) What does `hue='species'` do in `sns.histplot()`?

**Answer:** Separates species by color.

**17.** (Multiple Choice) Two groups have 500 and 50 rows. To compare the **shapes** of their distributions, use:
A) `stat='count'`  B) `multiple='stack'`  C) `stat='percent', common_norm=False`  D) `binwidth=1`

**Answer:** C

**18.** (Short Answer) Explain each part of a box plot: the box, the line inside it, the whiskers, and the dots.

**Answer:** Box Q1–Q3; line median; whiskers extreme observations within fences; dots beyond fences.

**19.** (Short Answer) Name one thing a violin plot shows that a box plot hides, and one thing a strip plot shows that a violin hides.

**Answer:** Violin shows density shape; strip shows individual points.

**20.** (Short Answer) How do you read a group's median from an ECDF plot?

**Answer:** Find x at cumulative proportion 0.5.

**21.** (True/False) A KDE curve always stays within the actual range of the data.

**Answer:** False

**22.** (Short Answer) Why does `showfliers=False` make sense when you draw a strip plot on top of a box plot?

**Answer:** Strip already draws all points, avoiding duplicate fliers.


---

## Section D — Seaborn: Relationships and Categories

**23.** (Short Answer) Name two ways to reduce overplotting in a scatter plot.

**Answer:** Transparency and smaller markers.

**24.** (Short Answer) In the penguins data, one `regplot` line through all the points slopes down, but one line per species slopes up. What's this called, and what's the lesson for fitting trend lines?

**Answer:** Simpson’s paradox; inspect groups before fitting a combined line.

**25.** (Short Answer) Why did the four Anscombe datasets get identical lines from `lmplot`?

**Answer:** They share the same least-squares slope and intercept.

**26.** (Short Answer) What's the difference between `countplot` and `barplot`?

**Answer:** Countplot counts rows; barplot estimates a statistic.

**27.** (Multiple Choice) `sns.barplot(..., errorbar='sd')` draws error bars showing:
A) the 95% confidence interval  B) the standard error  C) one standard deviation of the individual values  D) the IQR

**Answer:** C

**28.** (Short Answer) What does Seaborn's default error bar on a `barplot` represent?

**Answer:** A 95% bootstrap confidence interval for the mean.

**29.** (Short Answer) What does a `pointplot` with crossing or diverging lines tell you?

**Answer:** Possible interaction: group differences change across categories.

**30.** (Short Answer) Should a correlation heatmap use a diverging or a sequential color map? What about a heatmap of survival rates? Why?

**Answer:** Diverging for signed correlations centered at zero; sequential for rates from zero to one.


---

## Section E — Choosing and Telling

**31.** (Short Answer) Why must bar charts start at zero, when line charts don't have to?

**Answer:** Bar lengths encode magnitude from baseline; lines encode positions and changes.

**32.** (Short Answer) Name the chart you'd choose for each: (a) the distribution of one numeric column, (b) the mix of categories within each group, (c) the relationship between two numeric columns.

**Answer:** Histogram; 100% stacked bar; scatter plot.

**33.** (Short Answer) What's a palette dictionary, and why use one across a whole report?

**Answer:** Mapping categories to colors, keeping meanings consistent.

**34.** (Short Answer) Rewrite this descriptive title as a finding title: "Mean Body Mass by Species."

**Answer:** Gentoo penguins are heavier on average.

**35.** (True/False) Every bar in a bar chart should have its own distinct color.

**Answer:** False

**36.** (Short Answer) Give two reasons to look at a chart **and** the matching numbers, rather than just one of them.

**Answer:** Charts reveal shape and outliers; numbers provide exact values and sample sizes.

