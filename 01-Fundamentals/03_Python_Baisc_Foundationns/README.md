<div align="center">

# 🧱 03 · Python Basic Foundations

**Identifiers, naming conventions, literals, comments, the `print()` function, and escape sequences: the building blocks of every Python program.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=FFD43B)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![PEP 8](https://img.shields.io/badge/Style-PEP_8-306998?style=for-the-badge)

</div>

---

## 📂 What's in This Folder

| Notebook | What You'll Find |
|----------|------------------|
| [`Identifiers_Comments_print_escchar.ipynb`](./Identifiers_Comments_print_escchar.ipynb) | Identifier rules, naming conventions, constants, literals, comments and docstrings, built-in functions, `print()` with `sep` and `end`, and escape sequences |

> 💡 Run the notebook **top to bottom** with **Shift + Enter**. Some cells raise a `SyntaxError` **on purpose** to show which names Python rejects.

---

## 🎯 Learning Objectives

By the end of this module you will be able to:

- ✅ Apply the **5 rules** for naming identifiers
- ✅ Choose the right **naming convention** (snake_case, PascalCase, UPPER_CASE, and so on)
- ✅ Tell the difference between an **identifier** and a **literal**
- ✅ Write **comments** and **docstrings** that document your code
- ✅ Control output with **`print()`** and its `sep` and `end` parameters
- ✅ Use **escape sequences** such as `\n`, `\t`, `\"`, and `\\`

---

## 🏷️ 1. Identifiers

An **identifier** is a name for a variable, function, class, module, or object.

### The 5 Rules

| # | Rule | ❌ Invalid | ✅ Valid |
|:-:|------|-----------|---------|
| 1 | Only letters, digits, and underscores | `ca$h` | `cash` |
| 2 | Must start with a letter or `_`, never a digit | `123total` | `total123` |
| 3 | No special characters (`@ # $ % - !`) | `total-cost` | `total_cost` |
| 4 | Keywords can't be used | `if = 100` | `if_value = 100` |
| 5 | Case-sensitive | — | `cost` and `Cost` are **different** names |

```python
import keyword
print(keyword.kwlist)   # every reserved word Python won't let you use as a name
```

---

## 🐍 2. Naming Conventions

| Convention | Example | Used For |
|------------|---------|----------|
| `snake_case` | `student_name`, `calculate_average` | Variables, functions, modules |
| `PascalCase` | `BankAccount`, `EmployeeDetails` | Classes |
| `UPPER_CASE` | `PI`, `MAX_SIZE`, `DATABASE_URL` | Constants |
| `camelCase` | `studentName` | Java/JavaScript style, **not recommended** in Python |
| `_single_leading` | `_balance` | Internal use (non-public by convention) |
| `__double_leading` | `__password` | Name mangling to avoid accidental access |
| `__dunder__` | `__init__`, `__str__`, `__len__` | Special (magic) methods |

### 🔒 Constants

Python has **no true constants**. Writing a name in `UPPER_CASE` is a convention that tells other developers "don't change this."

```python
PI = 3.147
MAX = 200
```

---

## 🔢 3. Literals

A **literal** is a fixed value written directly in your code.

| Literal Type | Examples |
|-------------|----------|
| Integer | `10`, `25`, `100` |
| Float | `3.14`, `99.99` |
| String | `"Python"`, `'Hello'` |
| Boolean | `True`, `False` |
| Special | `None` |
| List / Tuple / Set | `[1, 2, 3]`, `(1, 2, 3)`, `{1, 2, 3}` |
| Dictionary | `{"name": "John"}` |

### Identifier vs Literal

```python
total_cost = 15000
# total_cost → identifier (a name)
# =          → operator
# 15000      → literal (a value)
```

**Strings** can use single quotes, double quotes, or triple quotes for multi-line text.

---

## 💬 4. Comments & Docstrings

Comments explain code and are **ignored** when Python runs.

```python
# Single-line comment
age = 25  # Inline comment

# Python has no multi-line comment syntax,
# so use several single-line comments.
```

**Docstrings** are triple-quoted strings that document modules, classes, and functions:

```python
def add_two_numbers(a: int, b: int):
    """
    Takes two integers and returns their sum.
    """
    return a + b
```

---

## 🧰 5. Built-in Functions

Built-in functions come with Python and need no import.

| Function | Purpose |
|----------|---------|
| `print()` | Display output |
| `input()` | Read user input |
| `len()` | Number of items in an object |
| `type()` | Data type of an object |
| `int()`, `float()`, `str()`, `bool()` | Convert between types |
| `sum()`, `max()`, `min()` | Aggregate values |

---

## 🖨️ 6. The `print()` Function

```python
print(*args, sep=' ', end='\n', file=None, flush=False)
```

| Feature | Example | Output |
|---------|---------|--------|
| Single value | `print("Hello")` | `Hello` |
| Blank line | `print()` | *(empty line)* |
| Multiple values | `print("ABC", "DEF", 100, True)` | `ABC DEF 100 True` |
| Custom separator | `print("ABC", "DEF", sep="_*_")` | `ABC_*_DEF` |
| Custom ending | `print("ABC", end="\t")` | `ABC` followed by a tab, no newline |
| Both together | `print("A", "B", sep="--", end="")` | `A--B` with the next print on the same line |

> 💡 Use `help(print)` in any cell to see the full documentation.

---

## 🔤 7. Escape Sequences

Escape sequences start with a backslash `\` and represent characters that are hard to type or have special meaning.

| Sequence | Meaning | Example |
|:--------:|---------|---------|
| `\n` | New line | `print("Line 1\nLine 2")` |
| `\t` | Tab | `print("Name\tAge")` |
| `\\` | Backslash | `print("C:\\Users\\bsaiv")` |
| `\'` | Single quote | `print('I\'m fine')` |
| `\"` | Double quote | `print("He said \"Hi\"")` |
| `\b` | Backspace | — |
| `\r` | Carriage return | — |

---

## 📋 Module Recap

| Concept | One-line Summary |
|---------|------------------|
| **Identifier** | A name for a program element; letters, digits, and `_`, never starting with a digit |
| **Keyword** | A reserved word that can't be used as a name |
| **Naming conventions** | `snake_case` for variables/functions, `PascalCase` for classes, `UPPER_CASE` for constants |
| **Literal** | A fixed value written directly in code |
| **Comment** | A `#` note that Python ignores |
| **Docstring** | A triple-quoted string that documents a function, class, or module |
| **`print()`** | Shows output; `sep` sets what goes between values, `end` sets what goes after |
| **Escape sequence** | A `\` code for special characters such as newline and tab |

---

## 🏭 Production Tip

> Follow **[PEP 8](https://peps.python.org/pep-0008/)** for naming and let tools enforce it. A linter such as `ruff` or `flake8` catches bad names and style issues automatically, so code reviews can focus on logic. For Windows paths, prefer raw strings (`r"C:\Users\bsaiv"`) or `pathlib.Path` over doubling every backslash.

---

<div align="center">

⬅️ [Previous: Introduction to Programming & Python Internal Execution](../02_Introduction_To_Programming&Python_Internal_Execution/) &nbsp;·&nbsp; 📁 [Back to Fundamentals](../) &nbsp;·&nbsp; 🏠 [Main Roadmap](../../README.md)

</div>
