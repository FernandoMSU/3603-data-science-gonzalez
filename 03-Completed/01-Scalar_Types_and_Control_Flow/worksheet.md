# 📝 Worksheet: 02 - Scalar Types and Control Flow

Use this worksheet to reinforce your understanding of variables, arithmetic, comparisons, and decision logic. Each section ends with an **🤖 Explain It** prompt — write your explanation in your own words, then (optionally) paste it into an AI tutor and ask it to point out anything you got wrong or left out.

---

## 🧠 Section 1: Scalar Types and Casting

1. What is the output of the following code?

```python
x = 10
print(type(x))
```

   `Answer:` `<class 'int'>`

2. What scalar type would best represent:
   - A person's name: 'str'
   - Their age: 'int'
   - Whether they passed a test: 'bool'

3. Why does `int('21')` work, but `int('twenty-one')` raise an error?  
   `Answer:` int('21') works because the string contains a valid integer. int('twenty-one') raises a ValueError because Python cannot convert the written word directly into an integer.

---

### ✏️ Task: Type Practice

```python
# Create a variable for each type and print its value and type.
# Example: an int, float, str, and bool.
age = 21
price = 15.50
name = "Fernando"
passed = True

print(age, type(age))
print(price, type(price))
print(name, type(name))
print(passed, type(passed))
```


### ✏️ Task: Arithmetic

```python
# Given: hours_worked = 37, hourly_rate = 15.50
# Print the total pay.
# Print the total pay rounded to 2 decimal places (hint: round()).
hours_worked = 37
hourly_rate = 15.50

total_pay = hours_worked * hourly_rate

print(total_pay)
print(round(total_pay, 2))
```

### ✏️ Task: Casting Round Trip

```python
# Given: user_input = "3.14159"
# Convert it to a float, then print it rounded to 2 decimal places.
user_input = "3.14159"
number = float(user_input)

print(round(number, 2))
```

### 🤖 Explain It

In your own words: why does `input()` always return a string, and why does that matter when you want to do math with what the user typed?
**Answer:** The input() function treats everything the user enters as text, even if they enter a number. If we want to perform mathematical operations, we need to convert the input into an int or float first. Otherwise, Python may combine the strings instead of adding the numbers.

---

## 🔁 Section 2: Comparison Operators

4. What does the `!=` operator mean?

   `Answer:` The != operator means not equal to. It returns True if two values are different and False if they are equal.

5. What will the following code print?

```python
a = 5
b = 3
print(a < b or b < 10)
```

   `Answer:` True

6. What does `0 <= score <= 100` check, and how would you write the same thing *without* chaining?  
   `Answer:` It checks whether the score is between 0 and 100, including both values. Without chaining, it can be written as `0 <= score and score <= 100`.

---

### ✏️ Task: Comparison Practice

```python
# Given: temperature = 98.6
# Print True if it's within normal human body temperature range (97.0 to 99.0), else False.
# Try it both as a chained comparison and as two separate comparisons joined with "and".
temperature = 98.6

# Chained comparison
print(97.0 <= temperature <= 99.0)

# Separate comparisons
print(97.0 <= temperature and temperature <= 99.0)
```

### 🤖 Explain It

In your own words: what's the difference between `=` and `==` in Python? Why does mixing them up cause errors (or worse, silently wrong code)?
**Answer:** The = operator assigns a value to a variable, while the == operator compares two values to check if they are equal. Mixing them up can cause syntax errors or prevent the program from working as intended.

**If you've written C++:** explain why `0 <= score <= 100` is safe to write in Python but dangerous to write in C++. What does the C++ version actually evaluate to, and how would you fix it?
**Answer:** Python supports chained comparisons, but C++ evaluates the first comparison as true or false (1 or 0) and then compares that result to 100. This makes the condition always true for ordinary numeric scores. To fix it in C++, I would use `0 <= score && score <= 100`.
---

## 🔀 Section 3: Control Flow

7. Write a conditional that prints "Pass" if a grade is >= 70, and "Fail" otherwise.

```python
# Your code:
grade = 85

if grade >= 70:
    print("Pass")
else:
    print("Fail")
```

8. What does `elif` allow you to do that separate `if` statements don't?  
  `Answer:` The elif statement allows you to check another condition only if the previous condition was false. Separate if statements check each condition independently, which means multiple code blocks can execute.

9. What will this print?

```python
age = 16
has_ticket = False
print(age >= 13 and has_ticket)
```

   `Answer:` False

---

### ✏️ Task: Multi-Branch Logic

```python
# Given: bmi = 22.5
# Print the BMI category:
# "Underweight" (< 18.5), "Normal" (18.5-24.9), "Overweight" (25-29.9), "Obese" (30+)
bmi = 22.5

if bmi < 18.5:
    print("Underweight")
elif bmi < 25:
    print("Normal")
elif bmi < 30:
    print("Overweight")
else:
    print("Obese")
```

### ✏️ Task: Multi-Line Branches

```python
# Given: cart_items = 3, member_since_days = 400
# In the if-branch (member_since_days >= 365): compute a "loyalty discount" of 15%,
#   print the discount amount, and print the final price.
# In the else-branch: print that there's no discount yet, and print the full price.
# Use item_price = 20.00 per item as the starting subtotal.
# Each branch should have at least 3 lines — this is the same shape as the
# "One Branch, Many Lines" example in the notebook.
cart_items = 3
member_since_days = 400
item_price = 20.00

subtotal = cart_items * item_price

if member_since_days >= 365:
    discount = subtotal * 0.15
    final_price = subtotal - discount
    print("Discount:", discount)
    print("Final price:", final_price)
else:
    final_price = subtotal
    print("No discount yet")
    print("Full price:", final_price)
```

### ✏️ Task: Your Turn

Write a program that asks for the weather and prints:
- "Bring sunscreen" if it's sunny
- "Take an umbrella" if it's raining
- "Check the forecast" otherwise
```python
weather = input("What is the weather? ").strip().lower()

if weather == "sunny":
    print("Bring sunscreen")
elif weather == "raining":
    print("Take an umbrella")
else:
    print("Check the forecast")
```
### 🤖 Explain It

In your own words: what's the difference between using `and` versus writing nested `if` statements to check two conditions? Do they always produce the same result?
**Answer:** The and operator checks two conditions in a single if statement, while nested if statements check one condition inside another. They can produce the same result when both conditions must be true, but nested if statements allow more flexibility because different actions can be performed for each condition.
---

## 🚀 Section 4: Going Further (Optional)

These pair with the "🔥 Challenge" sections in the notebooks — skip if you haven't gotten there yet.

### ✏️ Task: Conditional Expression

```python
# Rewrite this as a one-line conditional expression:
# if temperature > 90:
#     comfort = "too hot"
# else:
#     comfort = "fine"
comfort = "too hot" if temperature > 90 else "fine"
```

### ✏️ Task: Float Precision

```python
# Predict, then check: does 0.1 + 0.1 + 0.1 == 0.3 evaluate to True or False in Python?
# Write a "close enough" check instead of using == directly.
import math

# Prediction: False
print(0.1 + 0.1 + 0.1 == 0.3)

# Close enough comparison
print(math.isclose(0.1 + 0.1 + 0.1, 0.3))
```

### ✏️ Task: Match Statement

```python
# Given: grade_letter = 'B'
# Use match/case to print:
#   "Excellent" for 'A'
#   "Good" for 'B' or 'C'
#   "Needs improvement" for anything else (use the "_" wildcard case)
grade_letter = 'B'

match grade_letter:
    case 'A':
        print("Excellent")
    case 'B' | 'C':
        print("Good")
    case _:
        print("Needs improvement")
```

### 🤖 Explain It

**If you've written C++:** how is Python's `match`/`case` similar to a C++ `switch`? What can `match` do (strings, multiple values per case with `|`) that a plain C++ `switch` can't?
**Answer:** Python's match/case is similar to a C++ switch because both allow you to choose between multiple cases based on a value. However, Python allows you to match strings and combine multiple values in one case using the | operator. C++ switch statements do not directly support strings and require separate case labels for multiple values.
---

## 🧾 Submit Checklist

- [x] I practiced creating and casting each scalar type.
- [x] I used arithmetic operators, including `//` and `%`.
- [x] I wrote conditionals using comparison and logical operators.
- [x] I used a chained comparison at least once.
- [x] I wrote at least one branch with multiple lines inside it.
- [x] I completed the "Explain It" prompts in my own words.
