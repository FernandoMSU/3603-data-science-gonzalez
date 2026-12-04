# 📝 Quiz: 01 - Working with Data

30 questions covering lists, tuples, dictionaries, tabular data, JSON, and the "going further" topics from the Challenge sections. Mix of multiple choice, true/false, code-tracing, and short answer.

Try every question on your own first — the Answer Key is at the bottom, no peeking. If you're using an AI tutor, paste in *your answer* and ask it to check your reasoning rather than asking it to solve the question first.

---

## Section A — Lists

**1.** (Multiple Choice) Which of these creates an empty list?
**A) `[]`**  B) `{}`  C) `()`  D) `set()`

**2.** (Code Tracing) What prints?
```python
nums = [1, 2, 3]
nums.append(4)
print(nums)
```

**Answer:** `[1, 2, 3, 4]`

**3.** (Short Answer) What's the difference between `.remove()` and `.pop()` on a list?

**Answer:** `.remove()` removes an item by its value, while `.pop()` removes and returns an item by its index.

**4.** (Code Tracing) What prints?
```python
letters = ['a', 'b', 'c', 'd', 'e']
print(letters[1:4])
```

**Answer:** `['b', 'c', 'd']`

**5.** (True/False) Lists preserve the order items were added in.

**Answer:** True

**6.** (Short Answer) You want a new list containing only the items from an existing list that meet some condition (like "score >= 60"). Describe the pattern you'd use to build it.

**Answer:** Create an empty list, loop through the original list, use an `if` statement to check the condition, and use `.append()` to add the items that meet the condition.

---

## Section B — Tuples

**7.** (Multiple Choice) Which of these creates a tuple containing exactly one item?
A) `(5)`  **B) `(5,)`**  C) `[5]`  D) `tuple(5)`

**8.** (True/False) You can change the value of an element inside a tuple after it's created.

**Answer:** False

**9.** (Code Tracing) What prints?
```python
point = (3, 7)
x, y = point
print(y, x)
```

**Answer:** `7 3`

**10.** (Short Answer) Why can tuples be used as dictionary keys, but lists cannot?

**Answer:** Tuples are immutable and can be used as dictionary keys if their elements are hashable. Lists are mutable and cannot be used as dictionary keys.

**11.** (Code Tracing) What does `rest` equal?
```python
scores = (100, 90, 80, 70)
first, *rest = scores
print(rest)
```

**Answer:** `[90, 80, 70]`

**12.** (Short Answer) When a function is defined with `def total(*args):`, what type of object is `args` inside the function?

**Answer:** A tuple.

---

## Section C — Dictionaries

**13.** (Multiple Choice) Which method safely retrieves a value without raising an error if the key is missing?
A) `dict[key]`  **B) `.get(key)`**  C) `.pop(key)`  D) `.items()`

**14.** (Code Tracing) What prints (order doesn't matter)?
```python
d = {'a': 1, 'b': 2}
for k, v in d.items():
    print(k, v)
```

**Answer:**

```text
a 1
b 2
```

**15.** (Short Answer) You have `names = ['Ana', 'Ben']` and `scores = [90, 85]`. Describe two different ways to combine them into a single dictionary.

**Answer:** Use `dict(zip(names, scores))` or create an empty dictionary and loop through both lists using `zip()` to add each name and its corresponding score.

**16.** (True/False) A dictionary can have two identical keys with different values.

**Answer:** False

**17.** (Code Tracing) What prints?
```python
student = {'name': 'Ana', 'grades': {'math': 90, 'art': 85}}
print(student['grades']['math'])
```

**Answer:** `90`

---

## Section D — Going Further (Bonus)

**18.** (Short Answer) Rewrite this loop as a one-line list comprehension:
```python
squares = []
for n in range(5):
    squares.append(n ** 2)
```

**Answer:** `squares = [n ** 2 for n in range(5)]`

**19.** (Short Answer) What does `zip(names, scores)` produce when you loop over it?

**Answer:** It produces tuples containing each name paired with its corresponding score.

**20.** (Short Answer) What's one advantage of `collections.namedtuple` over a plain tuple?

**Answer:** A named tuple allows you to access elements by their field names instead of only by their indexes.

---

## Section E — Lists in Depth

**21.** (Code Tracing) What prints?
```python
a = [1, 2]
b = [3, 4]
a.append(b)
print(a)
```

**Answer:** `[1, 2, [3, 4]]`

**22.** (Multiple Choice) Given `a = [1, 2]` and `b = [3, 4]`, which produces `[1, 2, 3, 4]` **and** modifies `a` in place?
A) `a + b`  B) `a.append(b)`  **C) `a.extend(b)`**  D) `a.append(*b)`

**23.** (Code Tracing) What prints?
```python
grid = [[1, 2, 3], [4, 5, 6]]
print(grid[1][0])
```

**Answer:** `4`

**24.** (Code Tracing) What prints?
```python
items = ['a', 'b', 'c', 'd']
items.pop(1)
del items[0]
print(items)
```

**Answer:** `['c', 'd']`


**25.** (Short Answer) Name one situation where `for i in range(len(mylist)):` is the right choice over `for item in mylist:`.

**Answer:** When you need to modify elements in the original list using their indexes.

---

## Section F — Tables & JSON

**26.** (Code Tracing) What prints?
```python
people = [
    {'name': 'Ana', 'major': 'CS'},
    {'name': 'Ben', 'major': 'Math'},
]
print(people[1]['major'])
```

**Answer:** `Math`

**27.** (Short Answer) You have a list of student records and want to change the major of the student in row 2. Assuming `roster` is the list, write the one line that does it.

**Answer:** `roster[2]['major'] = 'CS'`

**28.** (Code Tracing) What prints?
```python
roster = [{'major': 'CS'}, {'major': 'Math'}]
by_row = {i: row for i, row in enumerate(roster)}
by_row[0]['major'] = 'Data Science'
print(roster[0]['major'])
```

**Answer:** `Data Science`

**29.** (Multiple Choice) In JSON, the value `null` becomes which Python value after `json.loads()`?
A) `0`  B) `''`  **C) `None`**  D) `False`

**30.** (Short Answer) In a GeoJSON `Point`, the coordinates are written as `[-98.5, 33.9]`. Which number is the latitude?

**Answer:** `33.9`

