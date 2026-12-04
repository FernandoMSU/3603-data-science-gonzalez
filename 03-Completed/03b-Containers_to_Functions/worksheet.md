# 📝 Worksheet: 03b - Containers → Functions

Do this worksheet **on paper, without a computer**. The point is to practice being the computer. Each section ends with an **🤖 Explain It** prompt: write your explanation in your own words, then (optionally) paste it into an AI tutor and ask it to point out anything you got wrong or left out.

---

## 🧠 Section 1: Trace a Loop

Fill in the table for this code:

```python
temps = [31, 45, 28, 52]
total = 0
count = 0
for t in temps:
    total += t
    if t <= 32:
        count += 1
```

| pass | `t` | `total` | `count` |
|------|-----|---------|---------|
| start | — | 0 | 0 |
| 1 | 31 | 31 | 1 |
| 2 | 45 | 76 | 1 |
| 3 | 28 | 104 | 2 |
| 4 | 52 | 156 | 2 |

Which **two** patterns are mixed together in this loop?  
`Answer:` Accumulate and Count.

> 🤖 **Explain It:** Explain the difference between Accumulate, Count, and Filter as if you were talking to someone who has never programmed.

'Answer:` Accumulate adds values together, Count keeps track of how many items meet a condition, and Filter keeps only the items that meet a condition.

---

## 🧠 Section 2: Pick Your Weapon

| Scenario | Container | Why? |
|----------|-----------|------|
| Daily step counts for a month | List | Stores daily values in order. |
| A playing card (rank, suit) | Tuple | Contains two related values with fixed positions. |
| Username → password hash | Dictionary | Maps each username to its password hash. |
| Every distinct IP address in a log file | Set | Stores unique values without duplicates. |
| Your class schedule, in order | List | Preserves order and allows changes. |


> 🤖 **Explain It:** Pick the scenario you were *least* sure about and argue for a different container than the one you chose.

`Answer:` A class schedule could also use a tuple because it preserves order and would work if the schedule does not change.

---

## 🧠 Section 3: Take It Apart

```python
course = {
    "title": "CMPS 3603",
    "students": [
        {"name": "Ana", "scores": [88, 92]},
        {"name": "Ben", "scores": [75, 81]}
    ]
}
```

Write the value after **each** step:

1. `course["students"]` → `[{"name": "Ana", "scores": [88, 92]}, {"name": "Ben", "scores": [75, 81]}]`
2. `course["students"][1]` → `{"name": "Ben", "scores": [75, 81]}`
3. `course["students"][1]["scores"]` → `[75, 81]`
4. `course["students"][1]["scores"][0]` → `75`

Write the expression that gets Ana's second score:  
`Answer:` `course["students"][0]["scores"][1]`

---

## 🧠 Section 4: Functions

1. What prints?

```python
def f(x):
    return x + 1

print(f(f(f(0))))
```

   `Answer:` `3`

2. What prints? Explain why.

```python
def shout(word):
    print(word.upper())

x = shout("hi")
print(x)
```

   `Answer:` 
   ```text
   HI
   None
   ```

   The function prints HI but returns None because it has no return statement.

3. Circle the **parameters** and underline the **arguments**:

```python
def greet(name, greeting):
    return greeting + ", " + name

greet("Ada", "Hello")
```
'Answer:`

   - Parameters: `name`, `greeting`
   - Arguments: `"Ada"`, `"Hello"`

> 🤖 **Explain It:** In your own words, explain `print()` vs. `return`. Then explain why getting it wrong breaks a pipeline.

`Answer:` Print displays a value on the screen, while return sends a value back to the program. Using print instead of return breaks a pipeline because the next function receives None instead of the expected value.

---

## 🧠 Section 5: Contracts and Tests

Write a contract for a function `longest_word(words)`:

```text
IN:
OUT:
DOES:
```

Write one test of each kind:

- Normal: `longest_word(["cat", "elephant", "dog"])` → `"elephant"`
- Boundary: `longest_word(["cat"])` → `"cat"`
- Weird: `longest_word([])` → `None`

---

## 🧠 Section 6: Draw the Pipeline

> "Given a list of prices, drop any that are `0` or less, add 8.25% tax to each, then find the total."

1. Name each function you'd need.
2. For each one, write what goes **in** and what comes **out** (shape, not just "data").

| Function | IN | OUT |
|----------|----|-----|
| `positive_prices` | List of numbers | List of positive numbers |
| `add_tax` | List of positive numbers | List of prices including tax |
| `total` | List of numbers | A number |

3. Draw the pipeline with arrows, labeling each arrow with the data's shape.

```text
          prices
             |
      (list of numbers)
             |
             v
      positive_prices
             |
   (list of positive numbers)
             |
             v
          add_tax
             |
   (list of prices with tax)
             |
             v
           total
             |
          (number)
             |
             v
        final total
```

> 🤖 **Explain It:** Why is a pipeline of small functions easier to fix than one big block of code?

`Answer:` Each function can be tested separately, making it easier to find and fix bugs without changing the entire program.
