# 📝 Quiz: 05 - Foundations

45 questions covering all 8 Foundations notebooks, in order: magic commands, Jupyter workflow, getting help, Markdown, files and paths, data I/O, plotting with NumPy, and timing. Mix of multiple choice, true/false, code-tracing, and short answer.

This is a conceptual self-check. For hands-on practice writing and running real code, see `Foundations_Quiz.ipynb` in this folder.

Try every question on your own first. The Answer Key is at the bottom, no peeking. If you're using an AI tutor, paste in *your answer* and ask it to check your reasoning rather than asking it to solve the question first.

---

## Section A — Magic Commands (01)

**1.** (Multiple Choice) Which magic command shows your current working directory?
A) `%pwd`  B) `%cd`  C) `%ls`  D) `%dir`

**Answer:** A

**2.** (Short Answer) What's the difference between a line magic (`%pwd`), a cell magic (`%%writefile`), and a shell command (`!ls`)?

**Answer:** Line magic acts on one line; cell magic acts on a whole cell; shell command runs in the system shell.

**3.** (Code Tracing) A folder contains only `a.csv` and `b.txt`. What kind of value is stored in `files`, and what does it contain?
```python
files = !ls
```

**Answer:** A list-like SList containing a.csv and b.txt.

**4.** (True/False) `%cd ..  # go up one folder` moves you to the parent folder.

**Answer:** False

**5.** (Short Answer) Inside a notebook, why should you install packages with `%pip install` instead of `!pip install`?

**Answer:** `%pip install` installs packages into the active kernel's environment, while `!pip install` may use a different Python environment.

**6.** (True/False) `%who` only shows variable *names*, while `%whos` also shows their types and a value summary.

**Answer:** True


---

## Section B — Jupyter Workflow (02)

**7.** (Multiple Choice) In Command mode, which keyboard shortcut inserts a new cell *below* the current one?
A) `A`  B) `B`  C) `D D`  D) `M`

**Answer:** B

**8.** (Short Answer) What's the practical difference between Command mode and Edit mode? You press `B` and the letter "b" appears in your code. What happened, and what should you press?

**Answer:** Edit mode types text; Command mode manages cells. Press Esc.

**9.** (Code Tracing) What does this cell display when it runs?
```python
x = 5
x * 2
x * 3
```

**Answer:** 15

**10.** (Short Answer) A cell near the bottom of a notebook shows `[7]`, and the cell above it shows `[9]`. What does that tell you?

**Answer:** The lower cell ran earlier than the upper cell.

**11.** (True/False) If you delete the cell that created the variable `message`, `message` is removed from memory immediately.

**Answer:** False

**12.** (Short Answer) Why should you **Restart & Run All** before submitting a notebook?

**Answer:** To check execution from a clean kernel in order.


---

## Section C — Getting Help (03)

**13.** (Short Answer) `?` shows a docstring. What does `??` sometimes show that `?` doesn't, and why doesn't it always work?

**Answer:** Source code, when available; compiled functions may not expose it.

**14.** (Multiple Choice) The signature is `sorted(iterable, /, *, key=None, reverse=False)`. Which call is valid?
A) `sorted(iterable=nums)`  B) `sorted(nums, None, True)`  C) `sorted(nums, reverse=True)`  D) `sorted()`

**Answer:** C

**15.** (Code Tracing) What error does this raise, and what does it mean?
```python
numbers = [1, 2, 3]
numbers.mean()
```

**Answer:** AttributeError: lists have no mean method.

**16.** (Short Answer) A long traceback fills the screen. Which line should you read first, and why?

**Answer:** The last line, which names the error and message.

**17.** (Short Answer) What does `dir(obj)` give you that Tab completion doesn't?

**Answer:** A list of attribute names, including names not shown by completion.


---

## Section D — Markdown (04)

**18.** (Short Answer) What's the Markdown syntax for a level-2 heading (like `## Section 2`)?

**Answer:** `## Section 2`

**19.** (Short Answer) How do you write **inline** LaTeX math in a Markdown cell, versus a **block** equation on its own line(s)?

**Answer:** Inline `$...$`; block `$$...$$`.

**20.** (Short Answer) The Markdown text `The item costs $5 and the tax is $2.` renders strangely. Why, and how do you fix it?

**Answer:** Dollar signs trigger math; escape each with a backslash.

**21.** (Short Answer) You typed two lines directly under each other in a Markdown cell, but they render as **one** line. Name two ways to fix it.

**Answer:** Two trailing spaces or a blank line.

**22.** (Short Answer) Why might you add narrative Markdown cells between code cells instead of just writing code comments?

**Answer:** Narrative Markdown explains results and provides readable structure.


---

## Section E — Files and Paths (05)

**23.** (Code Tracing) What does this print?
```python
with open('x.txt', 'w', encoding='utf-8') as f:
    f.write('hi')

with open('x.txt', 'r', encoding='utf-8') as f:
    print(f.read())
```

**Answer:** `hi`

**24.** (Multiple Choice) Which file mode adds to the end of an existing file **without** erasing it?
A) `'r'`  B) `'w'`  C) `'a'`  D) `'x'`

**Answer:** C

**25.** (Code Tracing) What does this print?
```python
from pathlib import Path
p = Path('data') / 'sales_2026.csv'
print(p.name, p.stem, p.suffix)
```

**Answer:** `sales_2026.csv sales_2026 .csv`

**26.** (Short Answer) Why is it good practice to use a relative path (like `'data/file.csv'`) instead of an absolute path (like `'C:/Users/yourname/...'`) in a notebook you'll share or submit?

**Answer:** Relative paths are portable.

**27.** (Code Tracing) `scores.csv` contains the two lines `Name,Score` and `Alice,90`. What does this print, and why might that cause a problem?
```python
import csv
with open('scores.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.reader(f))
print(rows[1])
```

**Answer:** `['Alice', '90']`. The score is a string, so it must be converted to an integer before performing arithmetic.

**28.** (True/False) After saving `{'point': (3, 4)}` with `json.dump` and reading it back with `json.load`, you get back exactly the same dictionary.

**Answer:** False


---

## Section F — Data Input and Output (06)

**29.** (Short Answer) What does `pd.read_csv('file.csv')` return?

**Answer:** A DataFrame.

**30.** (Multiple Choice) Which DataFrame method shows summary statistics (mean, standard deviation, min/max, etc.)?
A) `.head()`  B) `.info()`  C) `.describe()`  D) `.columns()`

**Answer:** C

**31.** (Short Answer) You save a DataFrame with `df.to_csv('out.csv')`, read it back, and find an extra `Unnamed: 0` column. What caused it, and how do you prevent it?

**Answer:** The index was saved; use `index=False`.

**32.** (Short Answer) What does JSON written with `orient='records'` look like, and why is it usually the layout you want?

**Answer:** A list of row dictionaries, convenient for exchanging records.

**33.** (Short Answer) After `pd.read_csv`, the ZIP code `02108` shows up as `2108`. Why, and how do you fix it?

**Answer:** Numeric inference removed the zero; use `dtype={"Zip": str}`.

**34.** (Short Answer) What does `pd.read_excel('file.xlsx', sheet_name=None)` return?

**Answer:** A dictionary mapping sheet names to DataFrames.


---

## Section G — Plotting with NumPy and Matplotlib (07)

**35.** (Code Tracing) What do these two lines print?
```python
print([1, 2] * 2)
print(np.array([1, 2]) * 2)
```

**Answer:** `[1, 2, 1, 2]` and `[2 4]`.

**36.** (Matching) Choose the best chart (line, bar, scatter, or histogram) for each question:
a) Which department sold the most?
b) How did daily website visits change over a month?
c) Is there a relationship between price and units sold?
d) What is the distribution of customer order values?

**Answer:** a) bar; b) line; c) scatter; d) histogram.

**37.** (Short Answer) A histogram and a bar chart both draw rectangles. What's the difference in what they show?

**Answer:** Histograms group numeric ranges; bars compare categories.

**38.** (Short Answer) You call `plt.show()` and then `plt.savefig('chart.png')`, and the saved image is blank. Why?

**Answer:** Show may clear the figure; save first.

**39.** (Short Answer) On a box plot, what does the line **inside** the box represent, and what do the dots **beyond** the whiskers represent?

**Answer:** Median; possible outliers.


---

## Section H — Timing and Performance (08)

**40.** (Short Answer) What's the difference between `%time` and `%timeit`, and why is `%timeit` more trustworthy for comparisons?

**Answer:** %time runs once; %timeit repeats and summarizes variation.

**41.** (Short Answer) Why is a NumPy vectorized operation like `arr ** 2` usually much faster than a Python `for` loop doing the same calculation element by element?

**Answer:** Compiled vectorized operations avoid Python per-element overhead.

**42.** (True/False) A variable created inside a `%%timeit` cell is available in the cells after it.

**Answer:** False

**43.** (Short Answer) What's unfair about comparing `%timeit np.array(my_list) ** 2` against `%timeit arr ** 2` to decide whether squaring is fast?

**Answer:** The first includes array conversion.

**44.** (Short Answer) Why is `[s / max(scores) for s in scores]` slow for large lists? How would you fix it, and roughly what happens to its runtime when the list doubles in size?

**Answer:** `max(scores)` is recalculated for every element. Calculate it once before the comprehension. The original runtime is O(n²), so doubling the list size roughly quadruples the runtime.

**45.** (Multiple Choice) What does `%prun` show you?
A) Only the total time of the cell  B) How much time was spent in each function called  C) How much memory each variable uses  D) The source code of a function

**Answer:** B

