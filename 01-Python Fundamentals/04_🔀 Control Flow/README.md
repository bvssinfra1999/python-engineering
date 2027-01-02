<div align="center">

# 🔀 Control Flow

**Ask a question, choose a path, and make your program decide.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=FFD43B)
![Level](https://img.shields.io/badge/Level-Beginner-2EA44F?style=for-the-badge)

</div>

---

## 📖 Notes

📘 **[4.1 Control Flow: if, elif, else and match](./4.1_Control_Flow.pdf)**

Read one part of the notes, then run the file that goes with it.

| Part | Topics in the notes | Practice file |
|:--|:--|:--|
| **The basics** | 1 and 2 | 📓 [`4.1_Control_flow.ipynb`](./code/4.1_Control_flow.ipynb) |
| **Making choices** | 3 to 6 | 📓 [`4.1_Control_flow.ipynb`](./code/4.1_Control_flow.ipynb) |
| **Better conditions** | 7 to 9 | 📓 [`4.1_Control_flow.ipynb`](./code/4.1_Control_flow.ipynb) |
| **Short forms** | 10 to 12 | 📓 [`4.1_Control_flow.ipynb`](./code/4.1_Control_flow.ipynb) |
| **Check yourself** | 13 to 17 | 🐍 [`4.2_practise.py`](./code/4.2_practise.py) |

The notes end with common mistakes, practice tasks with answers, a mini project, and a one-page revision.

> [!TIP]
> `4.2_practise.py` runs all ten programs one after another, and most of them ask you to type something. To try just one, copy it into its own file.

---

## 🎯 What this module covers

### 1. The basics

| Topic | In simple words |
|:--|:--|
| **Control flow** | The order in which Python runs your lines |
| **Blocks** | Lines that belong together, marked by a colon and 4 spaces |

### 2. Making choices

| Topic | In simple words |
|:--|:--|
| **`if`** | Runs a block only when the condition is true |
| **`else`** | Runs when the condition is false |
| **`elif`** | Asks another question when the ones above were false |
| **Order** | Only the first true block runs, so the order matters |

### 3. Better conditions

| Topic | In simple words |
|:--|:--|
| **`and`, `or`, `not`, `in`** | Put more than one check in a condition |
| **Truthy and falsy** | Why `if name:` works, and which values count as false |
| **Nested `if`** | An `if` inside another `if`, and how to make it flat |

### 4. Short forms

| Topic | In simple words |
|:--|:--|
| **One-line `if`** | `"Adult" if age >= 18 else "Not adult"` |
| **`pass`** | Fills a block you have not written yet |
| **`match` and `case`** | Compares one value with fixed choices (Python 3.10+) |

### 5. Ten practice programs

| # | Program | What it uses |
|:-:|:--|:--|
| 1 | Number classification | Nested `if`, `%` |
| 2 | Largest of 3 numbers | `and`, one-line `if` |
| 3 | Divisible by 3 and 5 | `elif`, order |
| 4 | Leap year | `and` with `or` |
| 5 | Grade from marks | `elif`, checking bad input |
| 6 | Triangle type | Nested `if`, `and`, `or` |
| 7 | Calculator | `match` and `case` |
| 8 | Electricity bill | `elif` with slabs |
| 9 | ATM withdrawal | Checking for problems first |
| 10 | Login check | Flat `elif` |

## 👀 A first look

```python
marks = int(input("Marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 90:
    print("Grade A")
elif marks >= 60:
    print("Grade C")
else:
    print("Keep going")
```

Output, when you type `72`:

```text
Marks: 72
Grade C
```

---

## ✅ Checklist

- [ ] I can explain why the indentation matters
- [ ] I know how many blocks run in an `if`, `elif`, `else` chain
- [ ] I can say when to use `elif` and when to use a second `if`
- [ ] I can explain why `marks >= 40` must not come before `marks >= 90`
- [ ] I know why `if color == "red" or "blue":` is always true
- [ ] I can list the values that count as false
- [ ] I can turn a nested `if` into a flat one
- [ ] I wrote at least five of the ten programs without looking

---

<div align="center">

[⬅️ Previous: 03 🔤 Variables, Operators, Input/Output & Type Casting](../03_%F0%9F%94%A4%20Variables,%20Operators,%20Input%20Output%20%26%20Type%20Casting) &nbsp;•&nbsp; [Back to the curriculum](../../README.md#phase-1)

</div>
