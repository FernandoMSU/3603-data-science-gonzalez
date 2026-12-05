# 📝 Worksheet: 06 - Working with Data (Advanced)

Use this worksheet to reinforce Pandas Series/DataFrames and the core data-wrangling workflow: load, explore, select, clean, transform, sort/filter/search, group, and combine. Each section ends with an **🤖 Explain It** prompt — write your explanation in your own words, then (optionally) paste it into an AI tutor and ask it to point out anything you got wrong or left out.

---

## 🐼 Section 1: Series and DataFrames

1. What's the difference between a Pandas `Series` and a `DataFrame`? How does a list of dictionaries (from Module 03) turn into one?  
   `Answer:` A Series is a one-dimensional labeled array, while a DataFrame is a two-dimensional table. Each dictionary in a list becomes a row and its keys become column names.

2. If you add two `Series` together and a label appears in only one of them, what value do you get at that label, and why?  
   `Answer:` NaN, because Pandas aligns the Series by label and the other Series has no matching value.

---

### ✏️ Task: Series Basics

```python
# Create a Series from a dictionary mapping 4 of your classes to your grade in each.
# Print the Series, then print the average of all grades (hint: .mean()).
import pandas as pd
# Illustrative grades, not actual course grades.
grades = pd.Series({'Data Science': 90, 'Database Systems': 85,
                    'Network Security': 88, 'Algorithms': 92})
print(grades)
print(grades.mean())
```

### 🤖 Explain It

In your own words: how is a Pandas `Series` similar to a Python dictionary, and how is it similar to a list? What does it borrow from each?

*A Series has labels like dictionary keys and ordered values like a list. It supports both label-based and positional selection.*

---

## 📂 Section 2: Loading and Exploring

3. What does `df.info()` tell you that `df.describe()` doesn't?  
   `Answer:` It shows column names, data types, non-null counts and memory usage instead of summary statistics.

4. If `df.isnull().sum()` shows `Age: 177`, what does that number mean?  
   `Answer:` 177 passengers have missing Age values.

5. In `titanic.csv`, what does **one row** represent, and which column identifies each row?  
   `Answer:` One row represents one passenger, identified by PassengerId.

---

### ✏️ Task: First Look at a Dataset

```python
# Load pokemon.csv.
# Print its shape, its columns, and .describe() for just the numeric columns.
# Which column has the most missing values, if any?
import pandas as pd
pokemon = pd.read_csv('pokemon.csv')
print(pokemon.shape)
print(pokemon.columns.tolist())
pokemon.info()
print(pokemon.describe())
missing = pokemon.isna().sum()
print(missing.idxmax() if missing.max() > 0 else 'No missing values')
```

### 🤖 Explain It

In your own words: why is it worth running `.info()` and `.isnull().sum()` on a dataset *before* you start analyzing it, rather than jumping straight to the questions you actually care about?

*Checking types and missing values first helps me avoid calculations based on incorrect types or incomplete records.*

---

## 🎯 Section 3: Indexing and Selection

6. Rewrite this using `.loc[]` instead of bracket + `.iloc[]` mixed together — or explain why you can't mix them the way it's written:
```python
df.iloc[df['Age'] < 10]  # this is actually broken — why?
```
   `Answer:` Use `df.loc[df['Age'] < 10]`. .iloc expects positions or an unlabeled Boolean array, not an indexed Boolean Series.

7. What's wrong with `df[df['Age'] < 10 and df['Fare'] > 100]`, and how would you fix it?  
   `Answer:` Use `df[(df['Age'] < 10) & (df['Fare'] > 100)]`. Python and cannot combine Series element by element.

8. Rewrite `df[(df['Pclass'] == 1) | (df['Pclass'] == 2)]` with `.isin()`. Why is `.isin()` easier to read when there are five values to match instead of two?  
   `Answer:` Use `df[df['Pclass'].isin([1, 2])]`. A list of allowed values avoids repeating conditions.

---

### ✏️ Task: Titanic Slicing

```python
# Using titanic.csv:
# 1. Select passengers in 3rd class (Pclass == 3) who survived (Survived == 1).
# 2. Of those, show only the Name, Age, and Fare columns.
# 3. Sort the result by Fare, descending.
import pandas as pd
df = pd.read_csv('titanic.csv')
result = df.loc[(df['Pclass'] == 3) & (df['Survived'] == 1),
                ['Name', 'Age', 'Fare']].sort_values('Fare', ascending=False)
print(result)
print(result.iloc[:5])
print(df[df['Pclass'].isin([1, 2])].head())
```

### 🤖 Explain It

In your own words: why does `df.iloc[df['Age'] < 10]` not work, when `df.loc[df['Age'] < 10]` and `df[df['Age'] < 10]` both do?

*The Boolean Series has index labels. loc and bracket filtering align those labels, while iloc requires positional selection.*

---

## 🧼 Section 4: Cleaning

9. If a column has the values `['25', 'thirty', '35']`, what happens when you run `pd.to_numeric(col, errors='coerce')` on it?  
   `Answer:` The values become 25.0, NaN, and 35.0.

10. When would you choose `.dropna()` over `.fillna()`, and vice versa?  
   `Answer:` Drop missing records when essential information is unavailable; fill when a reasonable replacement preserves useful data.

11. A survey stores missing ages as `-1`. Why is that *worse* for analysis than a blank (`NaN`), and what one-line fix turns them into real missing values?  
   `Answer:` -1 is treated as a real number and lowers the mean. Use `df['age'] = df['age'].replace(-1, pd.NA)`.

12. Two rows share an `order_id` but have different amounts. Will `df.drop_duplicates()` remove one? What argument makes it compare only `order_id`?  
   `Answer:` No, because the amounts differ. Use `subset=['order_id']` in drop_duplicates().

---

### ✏️ Task: Clean a Column

```python
# Using ufo.csv:
# 1. Check .isnull().sum() for the whole dataset.
# 2. Pick the column with the most missing values.
# 3. Decide (and justify in a comment) whether dropping or filling makes more
#    sense for that specific column, then do it.
import pandas as pd
ufo = pd.read_csv('ufo.csv')
missing = ufo.isna().sum()
print(missing)
col = missing.idxmax()
print(col)
# Country is a category; keep sightings with unknown locations.
ufo[col] = ufo[col].fillna('Unknown')
print(ufo[col].isna().sum())
# Replace placeholder state values with real missing values.
ufo['state'] = ufo['state'].replace('UNKNOWN', pd.NA)
```

### 🤖 Explain It

In your own words: why might dropping rows with missing data be a bad idea if a large fraction of your dataset has at least one missing value somewhere?

*Dropping every incomplete row can remove useful information and bias the remaining sample.*

---

## 🧱 Section 5: Column Operations, Sorting, and Filtering

13. What's the difference between `df.rename(columns={'a': 'b'})` and `df.columns = ['b', 'c', 'd']`?  
   `Answer:` rename changes selected labels and returns a new DataFrame by default; assigning df.columns replaces every column label in order.

14. Rewrite this bracket-filter as a `.query()` call:
```python
df[(df['math_score'] >= 80) & (df['science_score'] >= 80)]
```
   `Answer:` `df.query('math_score >= 80 and science_score >= 80')`

15. If `status` is a brand-new column, what do the rows with `score >= 70` contain after `df.loc[df['score'] < 70, 'status'] = 'review'`? How do you give every row a default first?  
   `Answer:` Unmatched rows contain missing values. Set `df['status'] = 'ok'` before the conditional assignment.

---

### ✏️ Task: Build a Feature

```python
# Using students.csv:
# 1. Create a "total_score" column (math + science).
# 2. Sort by total_score, descending.
# 3. Print just the top 3 students' first_name and total_score.
import pandas as pd
students = pd.read_csv('students.csv')
students['total_score'] = students['math_score'] + students['science_score']
print(students.sort_values('total_score', ascending=False)[['first_name', 'total_score']].head(3))
```

### ✏️ Task: Loop vs. Vectorized

```python
# Using students.csv:
# 1. Build a list of each student's total score with an .itertuples() loop.
# 2. Compute the same totals with one whole-column expression.
# 3. Confirm they match, then use %timeit to compare the two.
import pandas as pd
students = pd.read_csv('students.csv')
def loop_totals():
    return [r.math_score + r.science_score for r in students.itertuples(index=False)]
def vector_totals():
    return students['math_score'] + students['science_score']
print(loop_totals() == vector_totals().tolist())
%timeit loop_totals()
%timeit vector_totals()
```

### 🤖 Explain It

In your own words: what does "feature engineering" mean in the context of `total_score` or `average_score` — why create a new column instead of just computing the value fresh every time you need it?

*Feature engineering creates useful new variables from existing data. Saving total_score makes it easier to reuse for filtering, sorting and analysis.*

---

## 🧩 Section 6: Grouping and Combining

16. Describe the three steps of `df.groupby('Pclass')['Survived'].mean()` (split, apply, combine) in plain words. What does the result tell you?  
   `Answer:` Split passengers by class, calculate the mean of Survived in each group, and combine the means into a Series. Each mean is the survival rate for that class.

17. What's the difference between `pd.concat()` and `.merge()`, and between a `'left'` and an `'inner'` merge?  
   `Answer:` concat stacks tables; merge matches keys. A left merge retains all left rows, while an inner merge retains only matching rows.

---

### ✏️ Task: Survival by Group

```python
# Using titanic.csv:
# 1. Find the survival rate by Pclass, then by Pclass AND Sex together.
# 2. Use .agg() to show, per Embarked port: passengers, average Fare, survival rate.
# 3. .reset_index() the result and sort it by survival rate, highest first.
import pandas as pd
titanic = pd.read_csv('titanic.csv')
print(titanic.groupby('Pclass')['Survived'].mean())
print(titanic.groupby(['Pclass', 'Sex'])['Survived'].mean())
ports = titanic.groupby('Embarked').agg(passengers=('PassengerId', 'size'), average_fare=('Fare', 'mean'), survival_rate=('Survived', 'mean'))
print(ports.reset_index().sort_values('survival_rate', ascending=False))
```

### ✏️ Task: Join Two Tables

```python
# Build a table of 5 students (student_id, name) and a table of 4 grades
# (student_id, grade), where one student has no grade.
# Merge them with how='left' and with how='inner'. How many rows does each give, and why?
import pandas as pd
students = pd.DataFrame([{'student_id': i, 'name': name} for i, name in enumerate(['Avery', 'Jordan', 'Sam', 'Riley', 'Morgan'], 1)])
grades = pd.DataFrame({'student_id': [1, 2, 3, 4], 'grade': [90, 85, 88, 92]})
left = students.merge(grades, on='student_id', how='left')
inner = students.merge(grades, on='student_id', how='inner')
print(left, len(left))
print(inner, len(inner))
# Left has 5 rows, including the missing grade; inner has 4 matching rows.
```

### 🤖 Explain It

In your own words: when you merge UFO sightings (state codes like `'tx'`) with populations (codes like `'TX'`), every state fails to match at first. Why, and what does that teach you about checking keys *before* you join?

*The keys differ in capitalization, so they do not match. I would strip spaces and standardize case in both tables before merging.*

---

## 🧾 Submit Checklist

- [ ] I created a `Series` and a `DataFrame` from Python containers (a dictionary or a list of dictionaries).
- [ ] I loaded a local CSV into a DataFrame and inspected it with `.info()` and `.describe()`.
- [ ] I used both `.loc[]` and `.iloc[]` at least once each.
- [ ] I filtered a DataFrame using a compound condition (`&` or `|`).
- [ ] I cleaned at least one column with `.fillna()`, `.dropna()`, or `pd.to_numeric()`.
- [ ] I created a new column and sorted by it.
- [ ] I removed duplicate rows or replaced a placeholder value with `NaN`.
- [ ] I filtered with `.isin()`, `.between()`, or `.str.contains()`.
- [ ] I used a whole-column (vectorized) calculation instead of a row-by-row loop.
- [ ] I summarized groups with `groupby()` (and `.agg()`), and combined tables with `pd.concat()` or `.merge()`.
- [ ] I completed the "Explain It" prompts in my own words.
