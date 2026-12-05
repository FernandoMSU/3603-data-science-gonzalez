# 📝 Worksheet: 05 - Foundations

Use this worksheet to reinforce the Jupyter/IPython tooling skills from this module. There's one section per notebook, in order. Each section ends with an **🤖 Explain It** prompt. Write your explanation in your own words, then (optionally) paste it into an AI tutor and ask it to point out anything you got wrong or left out.

---

## 🧙 Section 1: Magic Commands (01)

1. What magic command lists every variable currently in memory, along with its type?  
   `Answer:` `%whos`

2. What's the difference between a line magic (`%pwd`), a cell magic (`%%writefile`), and a shell command (`!ls`)?  
   `Answer:` Line magic acts on one line, cell magic on a whole cell, and shell commands run in the shell.

3. Why does `%cd ..  # go up` fail, and how do you fix it?  
   `Answer:` Put the comment on a separate line; the magic interprets it as an argument.

---

### ✏️ Task: Write, Run, and Reload

```python
# Use %%writefile to create tools.py containing a function shout(text)
# that returns text in uppercase with "!" on the end.
# Turn on %load_ext autoreload and %autoreload 2, then import tools and call shout().
# Rewrite tools.py so shout() adds "!!!" instead, and call it again WITHOUT restarting.
```

Draft solution:

**Solution:**

Cell 1:
```python
%%writefile tools.py
def shout(text):
    return text.upper() + '!'
```

Cell 2:
```python
%load_ext autoreload
%autoreload 2
import tools
print(tools.shout('hello'))
```

Cell 3:
```python
%%writefile tools.py
def shout(text):
    return text.upper() + '!!!'
```

Cell 4:
```python
print(tools.shout('hello'))
```

### 🤖 Explain It

In your own words: why can `!pip install` "succeed" while `import` still fails with `ModuleNotFoundError`? Why does `%pip` avoid the problem?

*!pip can install a package into a different Python environment than the one the notebook is using. %pip installs it into the active kernel's environment, which helps prevent import errors.*

---

## ⚡ Section 2: Jupyter Workflow (02)

4. What are the two Jupyter cell modes, and what key switches to each?  
   `Answer:` Command mode: Esc; Edit mode: Enter.

5. What do the numbers in `[3]`, `[4]`, `[12]` next to code cells tell you, and what *don't* they tell you?  
   `Answer:` Execution order, not physical cell order or proof of clean execution.

6. A cell's code ends with three expressions on three lines. How many of their values are displayed?  
   `Answer:` One (the last expression).

---

### ✏️ Task: Shortcut Drill

**Solution:**

- Press Esc to enter Command mode.
- Press B twice to insert two cells.
- Press M to convert one cell to Markdown.
- Press Y to convert the other cell to Code.
- Use the Move Cell Up keyboard command to move the Code cell above the Markdown cell.
- Select the Markdown cell and press D twice to delete it.
- Undo the deletion.
- Select the Code cell and press Shift+Enter to run it.

### ✏️ Task: Break It, Then Fix It

```python
# In three separate cells, IN THIS ORDER, type:
#   print(area)
#   width, height = 4, 5
#   area = width * height
# Get it to work by running cells out of order. Then Restart & Run All,
# watch it fail, and fix the ORDER so it runs top to bottom.
```

Draft solution:

**Solution:**

Cell 1:
```python
width, height = 4, 5
```

Cell 2:
```python
area = width * height
```

Cell 3:
```python
print(area)
```

Expected output: `20`

The original order fails after restarting the kernel because area is referenced before it is defined.

### 🤖 Explain It

In your own words, using the "recipe and kitchen" idea: why can a notebook look correct on your screen and still fail for your grader?

*The notebook is like a recipe, and the kernel is like a kitchen. Running cells out of order can leave variables in memory that hide missing steps. Restarting the kernel clears those variables and makes sure the notebook works from beginning to end.*

---

## 📚 Section 3: Getting Help (03)

7. What's the difference between `help(len)` and `len?`? Which one also works in a plain `.py` script?  
   `Answer:` Both show documentation; help(len) works in scripts.

8. In the signature `round(number, ndigits=None)`, which argument is required and which is optional? What's the optional one's default?  
   `Answer:` number required; ndigits optional, default None.

9. Name the error type for each: `'5' + 5`, `int('hello')`, `[1, 2][5]`, `{'a': 1}['b']`.  
   `Answer:` TypeError, ValueError, IndexError, KeyError.

---

### ✏️ Task: Investigate Without Searching

```python
# Using only ?, Tab/IntelliSense, dir(), and help() (no web searching):
# 1. Find a string method that checks whether a string contains only digits.
# 2. Use a wildcard search (np.*sum*?) to list NumPy functions with "sum" in the name.
# 3. Find out whether np.random.randint's upper limit is included. Prove it with code.
```

Draft solution:

**Solution:**

```python
import numpy as np

dir(str)
help(str.isdigit)
print('123'.isdigit())

np.*sum*?

np.random.randint?
numbers = np.random.randint(0, 2, 1000)
print(numbers.min())
print(numbers.max())
```

The isdigit() method checks whether a string contains only digits. The wildcard search lists NumPy functions containing "sum". The randint() documentation confirms that the upper limit is excluded.

### 🤖 Explain It

In your own words: when would you reach for `?` versus `??` versus `help()` versus `dir()` versus the official docs? Is there a natural order you'd try them in?

*I would start with ? to quickly check the documentation and ?? if I need to see the source code. I would use help() for more detailed information and dir() to discover available methods and attributes. If I still need help, I would check the official documentation for examples.*

---

## 📝 Section 4: Markdown (04)

10. What's the difference between `*italic*` and `**bold**` in Markdown?  
    `Answer:` Single asterisks italicize; double asterisks bold.

11. Write the Markdown for a 2-item bulleted list where the second item has its own sub-bullet.  
    `Answer:` 
   ```markdown
   - First
   - Second
     - Sub-item
   ```

12. How do you show a literal price like `$5` in Markdown without it turning into math?  
    `Answer:` Escape the dollar sign: `\$5`.

---

### ✏️ Task: Mini Report

```markdown
# Write a Markdown cell with:
# - a level-2 heading
# - a short paragraph with a line break in the middle
# - a 3-item list
# - one inline LaTeX expression (try the mean, \bar{x})
# - a small table with a right-aligned number column
```

**Solution:**

```markdown
## Study Report

Study time by subject.  
The values are examples.

- Math
- Science
- History

Mean: $\bar{x}$

| Subject | Hours |
|---|---:|
| Math | 5 |
```

### 🤖 Explain It

In your own words: what's lost if you write an entire notebook as code + comments only, with no Markdown cells at all? When would *generating* Markdown from code (`display(Markdown(...))`) be better than typing it?

*Without Markdown cells, a notebook would be harder to read and understand because it would lack structure and explanations. Generating Markdown from code is useful when displaying results that change depending on the data, such as averages, totals, or summary statistics.*

---

## 📂 Section 5: Files and Paths (05)

13. What does the `with` keyword do when you open a file, and why is it preferred over a plain `open()`/`.close()` pair?  
    `Answer:` It closes the file automatically even if an exception occurs.

14. What's the difference between modes `'w'`, `'a'`, and `'x'`?  
    `Answer:` w overwrites, a appends, x creates exclusively.

15. For `Path('reports') / 'final.pdf'`, what are the `.name`, `.stem`, `.suffix`, and `.parent`?  
    `Answer:` final.pdf, final, .pdf, reports.

---

### ✏️ Task: Build, Save, Reload

```python
# Create a dictionary describing yourself (name, major, hobbies as a list).
# Save it to a JSON file with indent=2 (use pathlib to build the path).
# Read it back into a NEW variable and confirm it matches the original with ==.
# Then add a tuple to the dictionary and repeat. Does it still match? Why not?
```

**Solution:**

```python
import json
from pathlib import Path

p = Path('me.json')

me = {
    'name': 'Fernando',
    'major': 'Computer Science',
    'hobbies': ['Gaming', 'Jiu-Jitsu']
}

p.write_text(json.dumps(me, indent=2))
loaded_me = json.loads(p.read_text())
print(loaded_me == me)

me['point'] = (3, 4)
p.write_text(json.dumps(me, indent=2))
loaded_me = json.loads(p.read_text())
print(loaded_me == me)
```

The first comparison returns True. The second returns False because JSON converts tuples into lists when saving and reloading the data.

### ✏️ Task: Find Files

```python
# Write three small .txt files into a folder using a loop.
# Use glob('*.txt') to find them WITHOUT typing their names, and print each
# file's name and size in bytes.
```

**Solution:**

```python
from pathlib import Path
folder=Path('notes'); folder.mkdir(exist_ok=True)
for i in range(3):
    (folder/f'{i}.txt').write_text('Hello')
for path in folder.glob('*.txt'):
    print(path.name,path.stat().st_size)
```

### 🤖 Explain It

In your own words: why does `csv.reader` give you `'90'` instead of `90`, and why does splitting a CSV line on `','` break on a value like `"Smith, John"`?

*The csv.reader returns values as strings because CSV files store data as text. We need to convert numeric values before performing calculations. Splitting a line using a comma does not recognize quoted values, so a name like "Smith, John" would incorrectly be separated into two fields. The csv.reader handles quoted commas correctly.*

---

## 📊 Section 6: Data Input and Output (06)

16. Name three things `.info()` tells you about a DataFrame that `.head()` doesn't.  
    `Answer:` Column types, non-null counts, memory usage.

17. What does `index=False` do in `df.to_csv(...)`, and what happens if you forget it?  
    `Answer:` It omits row labels; otherwise an extra index column may appear.

18. When would you use `pd.json_normalize()` instead of `pd.read_json()`?  
    `Answer:` For flattening nested JSON records.

---

### ✏️ Task: CSV Round Trip

```python
# Create a small DataFrame from a dictionary of lists (use pd.DataFrame(your_dict)).
# Save it to a CSV, then read that CSV back into a new DataFrame.
# Use .equals() to confirm the reloaded DataFrame matches the original.
```

**Solution:**

```python
import pandas as pd

df = pd.DataFrame({
    'Course': ['Math', 'Science'],
    'Hours': [5, 8]
})

df.to_csv('data.csv', index=False)
loaded_df = pd.read_csv('data.csv')

print(df.equals(loaded_df))
```

### ✏️ Task: Convert Between Formats

```python
# Take the same DataFrame and save it as JSON (orient='records') and as Excel.
# Read the Excel file back and convert it to a CSV.
# Print the raw text of the JSON and CSV files and compare them.
```

**Solution:**

```python
from pathlib import Path

df.to_json('data.json', orient='records')
df.to_excel('data.xlsx', index=False)

excel_df = pd.read_excel('data.xlsx')
excel_df.to_csv('converted.csv', index=False)

print(Path('data.json').read_text())
print(Path('converted.csv').read_text())
```
JSON stores the data as a list of dictionaries with named keys, while CSV stores the data in rows and columns separated by commas. Both contain the same information but use different structures.

### 🤖 Explain It

In your own words: what information can get lost or changed when converting Excel → CSV, or CSV → DataFrame? Give two examples.

*When converting Excel to CSV, formatting and additional worksheets can be lost because CSV only stores plain text in a single table. When loading a CSV into a DataFrame, Pandas may automatically interpret ZIP codes as numbers and remove their leading zeros.*

---

## 📈 Section 7: Plotting with NumPy (07)

19. What's the difference between `[1, 2, 3] * 2` and `np.array([1, 2, 3]) * 2`?  
    `Answer:` The list repeats; the array multiplies each element.

20. What does `plt.legend()` require in order to show meaningful labels (hint: think about the `plot()` calls before it)?  
    `Answer:` Plot calls need meaningful label arguments.

21. Which chart would you use for: comparing categories, change over time, a relationship between two numbers, and the distribution of one number?  
    `Answer:` Bar, line, scatter, histogram.

---

### ✏️ Task: Compare Three Categories

```python
# Given: subjects = ["Math", "Science", "History"]
#        hours_studied = [5, 8, 3]
# Build a bar plot with a title and axis labels (with units).
# Save it to a PNG file, then display it.
```

**Solution:**

```python
import matplotlib.pyplot as plt
subjects=['Math','Science','History']
hours_studied=[5,8,3]
plt.bar(subjects,hours_studied)
plt.title('Study Time'); plt.xlabel('Subject'); plt.ylabel('Hours')
plt.savefig('study.png'); plt.show()
```

### ✏️ Task: Distribution

```python
# Generate 200 test scores with np.random.normal(75, 10, size=200).
# Plot a histogram and mark the mean with a vertical dashed line and a legend.
# Then show the same data as a box plot side by side, using subplots.
```

**Solution:**

```python
import numpy as np
import matplotlib.pyplot as plt

scores = np.random.normal(75, 10, size=200)

fig, ax = plt.subplots(1, 2)

ax[0].hist(scores)
ax[0].axvline(scores.mean(), linestyle='--', label='Mean')
ax[0].set_title('Test Score Distribution')
ax[0].legend()

ax[1].boxplot(scores)
ax[1].set_title('Test Score Box Plot')

plt.tight_layout()
plt.show()
```

### 🤖 Explain It

In your own words: why does a line plot make sense for `sin(x)` or monthly revenue but not for the categories `"Math"`, `"Science"`, `"History"`? What's different about the two kinds of data?

*A line plot works well for sin(x) or monthly revenue because the data has a meaningful order. Subjects like Math, Science, and History are separate categories without a natural numerical order. Connecting them with a line could suggest a trend that does not exist, so a bar chart would be more appropriate.*

---

## ⏱️ Section 8: Timing and Performance (08)

22. What's the difference between `%time`, `%timeit`, `%%time`, and `%%timeit`?  
    `Answer:` Line versus cell scope; time runs once, timeit repeats.

23. Name two things that make a timing comparison **unfair**.  
    `Answer:` Different input sizes or including setup in only one version.

24. What does `%prun` tell you that `%timeit` doesn't?  
    `Answer:` Time spent in individual functions.

---

### ✏️ Task: Timing Comparison

```python
# Build a list of the first 500,000 integers, and a NumPy array of the same.
# Use %timeit -o to compare squaring the list with a comprehension
# vs. squaring the array (numbers ** 2).
# Confirm both give the same values, then print how many times faster NumPy is.
```

**Solution:**

```python
import numpy as np

lst = list(range(500000))
numbers = np.arange(500000, dtype=np.int64)

print(np.array_equal([v**2 for v in lst], numbers**2))

a = %timeit -o [v**2 for v in lst]
b = %timeit -o numbers**2

print(f"NumPy is {a.average / b.average:.2f} times faster.")
```

### ✏️ Task: Find the Repeated Work

```python
# This function is slow. Time it, find the repeated work, fix it, and time it again:
def above_average(values):
    return [v for v in values if v > sum(values) / len(values)]
```

**Solution:**

```python
def above_average(values):
    return [v for v in values if v > sum(values) / len(values)]

values = list(range(1000))

%timeit above_average(values)

def above_average_fast(values):
    avg = sum(values) / len(values)
    return [v for v in values if v > avg]

print(above_average(values) == above_average_fast(values))

%timeit above_average_fast(values)
```

The original function calculates the average for every element. The improved function calculates the average once before the comprehension, reducing the time complexity from O(n²) to O(n).

### 🤖 Explain It

In your own words: why does `%timeit` run your code many times instead of just once like `%time`? And why should you "measure first" instead of rewriting code that just *looks* slow?

*The %timeit command runs code multiple times because a single measurement can be affected by other processes running on the computer. Repeated measurements provide a more reliable comparison. Measuring performance first helps identify actual bottlenecks instead of wasting time optimizing code that is already fast.*

---

## 🧾 Submit Checklist

- [x] I used at least 3 different magic commands, including one cell magic and one `!` shell command.
- [x] I fixed a notebook that only worked when run out of order, and I can explain why it failed.
- [x] I ran **Restart & Run All** on my notebooks before submitting.
- [x] I used `?`, `help()`, or `dir()` to look something up instead of guessing.
- [x] I wrote a Markdown cell with a heading, a list, a table, and LaTeX math.
- [x] I wrote and read back a text file, a JSON file, and a CSV file using `pathlib` paths.
- [x] I loaded data with Pandas and converted it between at least two formats.
- [x] I built at least one plot with a title, axis labels, and (if applicable) a legend, and saved it to a file.
- [x] I timed two approaches fairly with `%timeit`.
- [x] I uploaded each notebook's `NN-OutputFiles` folder along with the notebook.
- [x] I completed the "Explain It" prompts in my own words.
