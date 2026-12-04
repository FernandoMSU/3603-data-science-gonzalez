# 📝 Quiz: 03b - Containers → Functions

24 questions covering container choice, the loop patterns, nested expressions, function basics, `print` vs. `return`, mutation, and pipelines. Mix of multiple choice, true/false, code-tracing, and short answer.

Try every question on your own first. The Answer Key is at the bottom, so don't peek. If you're using an AI tutor, paste in *your answer* and ask it to check your reasoning, rather than asking it to solve the question for you.

---

## Section A — Containers

**1.** (Short Answer) Why is `scores = [87, 91, 74]` better than `score1 = 87`, `score2 = 91`, `score3 = 74`? Give two reasons.

**Answer:** A list allows us to store related values in one variable and makes it easier to loop through the values without repeating code.

**2.** (Code Tracing) What prints?
```python
scores = [87, 91, 74, 88, 95]
scores.append(60)
scores.remove(91)
print(scores[1], scores[-1], len(scores))
```
**Answer:** `74 60 5`

**3.** (Multiple Choice) Which container fits "Student ID → GPA" best?
A) list  B) tuple  **C) dictionary**  D) set

**4.** (Multiple Choice) Which container fits "an RGB color" best?
A) list  **B) tuple**  C) dictionary  D) set

**5.** (Short Answer) Give a better description of a tuple than "an immutable list."

**Answer:** A tuple represents an ordered group of related values with fixed positions, such as coordinates or an RGB color.

**6.** (Code Tracing) What prints?
```python
a = {"OOP", "Database", "Algorithms"}
b = {"Database", "Networks"}
print(a & b)
```

**Answer:** `{'Database'}`


**7.** (Code Tracing) Evaluate one step at a time. What is the value?
```python
students = [
    {"name": "Alice", "grade": 91},
    {"name": "Bob",   "grade": 84}
]
students[-1]["name"][0]
```

**Answer:** `'B'`

- `students[-1]` gives the last dictionary.
- `["name"]` gives `"Bob"`.
- `[0]` gives the first character, `"B"`.

---

## Section B — Patterns

**8.** (Short Answer) Accumulate and Count both start at `0`. What's the difference in how they update?

**Answer:** Accumulate adds the value of each item to the total, while Count increases the counter by 1 for each item that meets the condition.

**9.** (Code Tracing) What prints?
```python
nums = [4, -2, 7, -5, 3]
x = []
for n in nums:
    if n < 0:
        x.append(n)
print(x)
```

**Answer:** `[-2, -5]`

**10.** (Multiple Choice) Which pattern is question 9?
A) Accumulate  B) Count  **C) Filter**  D) Best So Far

**11.** (Short Answer) When finding the maximum with the Best So Far pattern, why should `best` start at the first item instead of `0`?

**Answer:** If all the numbers are negative, starting at 0 would incorrectly return 0. Starting with the first item ensures that the result is a value from the list.

---

## Section C — Function Basics

**12.** (Code Tracing) What prints when this cell runs?
```python
def square(x):
    return x * x
```

**Answer:** Nothing prints because the function is defined but never called.

**13.** (Short Answer) In `def area(width, height):` and `area(3, 5)`, which are the parameters and which are the arguments?

**Answer:** The parameters are `width` and `height`, and the arguments are `3` and `5`.

**14.** (Code Tracing) What prints?
```python
def square(x):
    return x * x

print(square(3) + square(square(2)))
```

**Answer:** `25`

**15.** (Code Tracing) What prints? (Careful!)
```python
def double(x):
    print(x * 2)

result = double(5)
print(result)
```

 **Answer:**

```text
10
None
```


**16.** (True/False) `print()` gives a value back to the program so it can be used in later calculations.

**Answer:** False. The `print()` function displays a value, while `return` sends a value back to the program.

**17.** (Code Tracing) What prints?
```python
def check(x):
    return "big"
    return "small"

print(check(1))
```

**Answer:** `big`


**18.** (Short Answer) Give three reasons functions are useful *besides* avoiding copy/paste.

**Answer:**

1. Functions make code easier to read and understand.
2. Bugs can be fixed in one place.
3. Functions can be tested individually.

---

## Section D — Functions + Containers

**19.** (Short Answer) Find the bug:
```python
def total(numbers):
    result = 0
    for n in numbers:
        result += n
        return result
```

**Answer:** The return statement is inside the loop, causing the function to return after processing only the first number. It should be outside the loop.

Corrected code:

```python
def total(numbers):
    result = 0
    for n in numbers:
        result += n
    return result
```

**20.** (Code Tracing) What prints?
```python
def add_one(values):
    values.append(1)
    return values

a = [5]
b = add_one(a)
print(a)
```

**Answer:** `[5, 1]`


**21.** (Code Tracing) What prints?
```python
nums = [3, 1, 2]
x = nums.sort()
print(x, nums)
```

**Answer:** `None [1, 2, 3]`

**22.** (Multiple Choice) `frequency(["a", "b", "a"])` from Notebook 05 turns a list into a...
A) number  B) bool  C) list  **D) dictionary**

**23.** (Short Answer) Write the contract (IN / OUT / DOES) for a function `count_above(numbers, threshold)`.

**Answer:**

- IN: A list of numbers and a threshold number.
- OUT: An integer.
- DOES: Counts and returns how many numbers are strictly greater than the threshold.

**24.** (Code Tracing) Given the functions from Notebook 06, what prints?
```python
numbers = [10, -3, 20, 30]
clean = remove_negatives(numbers)
print(above(clean, average(clean)))
```

**Answer:** `[30]`

- Clean list: `[10, 20, 30]`
- Average: `20.0`
- Numbers strictly above the average: `[30]`