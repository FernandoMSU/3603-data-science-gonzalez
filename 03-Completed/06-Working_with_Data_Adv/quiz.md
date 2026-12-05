# 📝 Quiz: 06 - Working with Data (Advanced)

47 questions covering Pandas Series/DataFrames, loading/exploring data, indexing/selection, cleaning, column operations, sorting/filtering/searching, grouping and combining tables, and a "going further" bonus. Mix of multiple choice, true/false, code-tracing, and short answer.

Try every question on your own first — the Answer Key is at the bottom, no peeking. If you're using an AI tutor, paste in *your answer* and ask it to check your reasoning rather than asking it to solve the question first.

---

## Section A — Series and DataFrames

**1.** (Short Answer) What's the difference between a Pandas `Series` and a `DataFrame`?

**1. Answer:** A Series is a one-dimensional labeled array, while a DataFrame is a two-dimensional labeled table.


**2.** (Code Tracing) What prints?
```python
s = pd.Series({'a': 1, 'b': 2})
print(s['a'])
```
**2. Answer:** `1`

**3.** (Short Answer) What does `df.shape` return?

**3. Answer:** A tuple containing the number of rows and columns.

**4.** (Short Answer) If you add two `Series` together and one has a label the other doesn't, what happens at that label?

**4. Answer:** The unmatched label produces a missing value (NaN).


**5.** (Short Answer) You have a list of dictionaries, one per student (the way you stored records in Module 03b). What does `pd.DataFrame(that_list)` turn each dictionary into?

**5. Answer:** Each dictionary becomes a row, and its keys become column names.

**6.** (Code Tracing) What prints?
```python
scores = pd.Series([70, 95, 88])
print(scores[scores > 80].tolist())
```

**6. Answer:** `[95, 88]`

---

## Section B — Loading and Exploring Data

**7.** (Multiple Choice) Which method shows summary statistics (mean, std, min/max) for numeric columns?
A) `.head()`  B) `.columns`  **C) `.describe()`**  D) `.shape`

**7. Answer:** **C) `.describe()`**

**8.** (Short Answer) What's the difference between what `.head()` and `.info()` each tell you about a DataFrame?

**8. Answer:** .head() displays the first few rows, while .info() displays column names, data types, non-null counts, and memory usage.

**8. Answer:** .head() displays the first few rows, while .info() displays column names, data types, non-null counts, and memory usage.

**9.** (Short Answer) How do you count how many missing values are in *each column* of a DataFrame?

**9. Answer:** `df.isna().sum()`

**10.** (Short Answer) What do `df.duplicated().sum()` and `df['col'].value_counts(dropna=False)` each tell you?

**10. Answer:** The first counts duplicate rows. The second counts occurrences of each unique value, including missing values.

**11.** (Short Answer) Titanic's `Age` column holds whole numbers, but its dtype is `float64`. Why?

**11. Answer:** The traditional integer dtype cannot represent NaN, so Pandas uses float64 to accommodate missing ages.

---

## Section C — Indexing and Selection

**12.** (Short Answer) What's the difference between `.loc[]` and `.iloc[]`?

**12. Answer:** .loc[] selects by labels, while .iloc[] selects by integer positions.


**13.** (Short Answer) Is `df.loc[0:4]` inclusive or exclusive of row `4`? What about `df.iloc[0:4]` and position `4`?

**13. Answer:** .loc[0:4] includes label 4, while .iloc[0:4] excludes position 4.


**14.** (Short Answer) What symbols does Pandas require for combining conditions when filtering a DataFrame (instead of the `and`/`or` keywords)?

**14. Answer:** `&` for AND, `|` for OR, and `~` for NOT.

**15.** (Short Answer) What does `df[df['Age'] < 10]` return?

**15. Answer:** All rows where Age is less than 10.

**16.** (Short Answer) Rewrite `df[(df['Embarked'] == 'C') | (df['Embarked'] == 'Q')]` using `.isin()`. Does `df['Age'].between(13, 19)` include ages 13 and 19?

**16. Answer:** `df[df['Embarked'].isin(['C', 'Q'])]`. Yes, .between(13, 19) includes both endpoints by default.

**17.** (Multiple Choice) Which one returns a `DataFrame` rather than a `Series`?
A) `df['Age']`  B) `df[['Age']]`  C) `df.Age`  D) `df.loc[0]`

**17. Answer:** **B) `df[['Age']]`**

**18.** (Short Answer) After `by_id = df.set_index('PassengerId')`, what does `by_id.loc[2]` select, and how is that different from `df.loc[2]`?

**18. Answer:** by_id.loc[2] selects the passenger whose PassengerId is 2. df.loc[2] selects the row with the original index label 2.

**19.** (Code Tracing) After `by_id = titanic.set_index('PassengerId')`, do `by_id.loc[3]` and `by_id.iloc[3]` select the same passenger? Why or why not?

**19. Answer:** No. by_id.loc[3] selects PassengerId 3, while by_id.iloc[3] selects the fourth row, which is PassengerId 4 in the original Titanic dataset.

**20. Answer:** `df[~df['Embarked'].isin(['S'])]`

**20.** (Short Answer) Write a filter for passengers who did **not** board at Southampton (`'S'`), using `~` and `.isin()`.

**21.** (Short Answer) What's wrong with `df[df['Age'] < 10]['child'] = True`, and what should you write instead?

**21. Answer:** Chained indexing may modify a temporary copy instead of the original DataFrame. Use `df.loc[df['Age'] < 10, 'child'] = True`.

---

## Section D — Cleaning

**22.** (Short Answer) What's the difference between `.dropna()` and `.fillna()`?

**22. Answer:** .dropna() removes rows or columns containing missing values, while .fillna() replaces missing values.

**23.** (Short Answer) What does `pd.to_numeric(col, errors='coerce')` do to a value like `'ninety'` in that column?

**23. Answer:** It converts the invalid value 'ninety' to NaN.

**24.** (True/False) `NaN` and an empty string `""` are always treated identically by `.isnull()`.

**24. Answer:** False.

**25.** (Short Answer) Two rows have the same `order_id` but different `amount`s. Does `df.drop_duplicates()` remove one of them? What would you write to keep only the last row for each `order_id`?

**25. Answer:** No, because the rows have different amounts. Use `df.drop_duplicates(subset=['order_id'], keep='last')`.

**26.** (Short Answer) A survey stores missing ages as `-1`. Why is that a problem for `df['age'].mean()`, and how do you fix it?

**26. Answer:** The value -1 incorrectly lowers the average. Replace it with a missing value using `df['age'] = df['age'].replace(-1, pd.NA)`.

**27.** (Short Answer) A date column holds `'2022-01-01'`, `'2022/03/01'`, and `'April 5, 2022'`. Why can `pd.to_datetime(col, errors='coerce')` turn two perfectly valid dates into `NaT`, and how do you fix it?

**27. Answer:** Pandas may infer a single date format from the first value. Use `pd.to_datetime(col, errors='coerce', format='mixed')` to handle different formats.

**28.** (Short Answer) Why does `.astype('int64')` fail on a column with missing values, while `.astype('Int64')` works?

**28. Answer:** int64 cannot represent missing values, while Int64 is a nullable integer type that supports pd.NA.

**29.** (Short Answer) Before deleting rows with a repeated `order_id`, why would you look at `df[df.duplicated(subset=['order_id'], keep=False)]` first?

**29. Answer:** It displays all rows with repeated order IDs so we can inspect their differences and decide which records to keep.

---

## Section E — Column Operations, Sorting, Filtering, and Searching

**30.** (Short Answer) How do you create a new column that's the sum of two existing numeric columns?

**30. Answer:** `df['total'] = df['col1'] + df['col2']`

**31.** (Short Answer) What does `.apply()` do that you could also do with a `for` loop over rows — and why is `.apply()` usually preferred?

**31. Answer:** .apply() applies a function to each value or row. It is usually preferred because it is more concise and avoids writing an explicit loop.

**32.** (Short Answer) What does `ascending=False` do inside `df.sort_values(by='score', ascending=False)`?

**32. Answer:** It sorts the scores from highest to lowest.

**33.** (Short Answer) What's the main advantage of `.query()` over bracket-based boolean filtering (`df[df['col'] > 5]`)?

**33. Answer:** .query() makes filtering expressions easier to read, especially when combining multiple conditions.

**34.** (Code Tracing) `bonus` is a brand-new column. What value do the rows with `score >= 80` get in it?
```python
df.loc[df['score'] < 80, 'bonus'] = 5
```

**34. Answer:** `NaN`

**35.** (Short Answer) To compute `price * qty` for every row, why should you write `df['price'] * df['qty']` instead of looping with `.iterrows()`? When *is* a loop (preferably `.itertuples()`) the right tool?

**35. Answer:** Vectorized multiplication operates on entire columns and is faster than iterating over rows. A loop is appropriate when performing sequential operations, external actions, or logic that cannot easily be vectorized.

**36.** (Short Answer) What do `case=False` and `na=False` each do in `df['name'].str.contains('an', case=False, na=False)`?

**36. Answer:** case=False makes the search case-insensitive, while na=False treats missing values as non-matches.

**37.** (Code Tracing) A student has `math = 95` and `average = 91`. What is their `award` after these three lines, and what would it be if the last two lines were swapped?
```python
df['award'] = 'None'
df.loc[df['average'] >= 85, 'award'] = 'Honor Roll'
df.loc[df['math'] >= 90, 'award'] = 'Math Star'
```

**37. Answer:** `Math Star`. If the last two lines were swapped, the award would be `Honor Roll`.

**38.** (Short Answer) What does `pd.cut(df['score'], bins=[0, 70, 90, 101], labels=['Low', 'Mid', 'High'], right=False)` do, and why is it usually better than `.apply()` with an `if`/`elif` function for the same job?


**38. Answer:** It categorizes scores into Low (0–69), Mid (70–89), and High (90–100) for integer scores. right=False excludes each interval's upper boundary. pd.cut() is vectorized, more concise, and usually faster than applying an if/elif function.

**39.** (Short Answer) What's the difference between `df.query('math_score >= minimum')` and `df.query('math_score >= @minimum')`?

**39. Answer:** Without @, minimum refers to a DataFrame column. With @minimum, it refers to an external Python variable.

**40.** (Code Tracing) What does each line return, and why are they different?
```python
books = pd.Series(['C++ Primer', 'C Programming'])
books.str.contains('C++').tolist()
books.str.contains('C++', regex=False).tolist()
```

**40. Answer:** The first returns `[True, True]` because C++ is interpreted as a regular expression in Python 3.13. The second returns `[True, False]` because regex=False searches for the literal string C++.

---

## Section F — Grouping and Combining

**41.** (Code Tracing) What does this return?
```python
df = pd.DataFrame({'team': ['A', 'B', 'A', 'B'], 'points': [10, 4, 20, 6]})
df.groupby('team')['points'].mean()
```

**41. Answer:**

```text
team
A    15.0
B     5.0
Name: points, dtype: float64
```

**42.** (Short Answer) Write a `groupby` with `.agg()` that gives, for each `team`, the number of rows and the total `points`, as columns named `games` and `total`.

**42. Answer:** `df.groupby('team').agg(games=('points', 'size'), total=('points', 'sum'))`

**43.** (Short Answer) When would you use `pd.concat()` instead of `.merge()`? What does `ignore_index=True` do?

**43. Answer:** Use pd.concat() to stack tables and .merge() to combine tables using matching keys. ignore_index=True creates a new sequential index when concatenating rows.

**44.** (Short Answer) In `orders.merge(prices, on='product_id', how='left')`, what happens to an order whose `product_id` isn't in `prices`? What would `how='inner'` do instead? And why does a merge on state codes fail when one table uses `'tx'` and the other uses `'TX'`?

**44. Answer:** A left join keeps the unmatched order and fills the missing price information with NaN. An inner join removes the unmatched order. State codes must match exactly because string comparisons are case-sensitive.


**45.** (Short Answer) In Titanic, `groupby('Pclass').size()` gives 216 for 1st class, but `groupby('Pclass')['Age'].count()` gives 186. Why are they different?

**45. Answer:** .size() counts all rows, while .count() counts only non-missing Age values. Therefore, 30 first-class passengers have missing ages.

**46.** (Short Answer) `purchases` has 6 rows. After `purchases.merge(buyers, on='buyer_id', how='left')`, it has 8. What probably happened, and how can `validate=` protect you?

**46. Answer:** The buyers table probably contains duplicate buyer IDs, causing some purchases to match multiple rows. Using validate='many_to_one' checks that buyer IDs are unique in the buyers table and raises an error if they are not.

---

## Section G — Going Further (Bonus)

**47.** (Short Answer) What do the `usecols` and `nrows` arguments to `pd.read_csv()` do, and when would you reach for them?

**47. Answer:** usecols selects specific columns to load, while nrows limits the number of rows loaded. They are useful for exploring large datasets and reducing memory usage.
