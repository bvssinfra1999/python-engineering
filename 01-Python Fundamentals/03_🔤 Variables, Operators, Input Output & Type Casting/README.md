<div align="center">

# 🔤 Variables, Operators, Input/Output & Type Casting

**Store values, work with them, talk to the user, and change one type into another.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=FFD43B)
![Level](https://img.shields.io/badge/Level-Beginner-2EA44F?style=for-the-badge)

</div>

---

## 📖 Notes

📘 **[3.1 Variables, Operators, Input/Output and Type Casting](./3.1_Variables_Operators_Input_Output_and_Type_Casting.pdf)**

Read one part of the notes, then run the file that goes with it.

| Part | Topics in the notes | Practice file |
|:--|:--|:--|
| **Variables** | 1 to 6 | 📓 [`1_Variables_InDepth.ipynb`](./code/1_Variables_InDepth.ipynb) |
| **Operators** | 7 to 13 | 📓 [`2_Operators&Expressions.ipynb`](./code/2_Operators%26Expressions.ipynb) |
| **Input and output** | 14 and 15 | 🐍 [`3_Input_Output.py`](./code/3_Input_Output.py) |
| **Types and casting** | 16 to 21 | 📓 [`4_Type_Conversion_Indepth.ipynb`](./code/4_Type_Conversion_Indepth.ipynb) |

The notes end with common mistakes, practice tasks with answers, and a one-page revision.

> [!TIP]
> Some notebook cells stop with an error on purpose, to show what the error looks like.

---

## 🎯 What this module covers

### 1. Variables

| Topic | In simple words |
|:--|:--|
| **Variables** | A name for a value, so you can use it again |
| **Naming rules** | Which names Python allows, and how to choose clear ones |
| **Basic data types** | `int` (`25`), `float` (`99.5`), `str` (`"Asha"`), `bool` (`True` or `False`) |
| **`type()`** | Shows which type a value is |

### 2. Operators

| Topic | In simple words |
|:--|:--|
| **Arithmetic** | Maths with `+`, `-`, `*`, `/`, `//`, `%` and `**` |
| **Assignment** | Storing and updating values with `=`, `+=`, `-=` and others |
| **Comparison** | Questions with a `True` or `False` answer: `==`, `!=`, `<`, `>`, `<=`, `>=` |
| **Logical** | Joining or reversing conditions with `and`, `or` and `not` |
| **Bitwise** | Working on the 0s and 1s of whole numbers: `&`, `\|`, `^`, `~`, `<<`, `>>` |
| **Order of operations** | Which part Python works out first, and how `( )` changes it |

### 3. Input and output

| Topic | In simple words |
|:--|:--|
| **`input()`** | Asks the user to type something. The answer is always text (`str`). |
| **`print()`** | Shows a result on the screen |

### 4. Type casting

| Topic | In simple words |
|:--|:--|
| **Explicit casting** | You change the type yourself with `int()`, `float()`, `str()` or `bool()` |
| **Implicit casting** | Python changes it for you, such as `2 + 0.5` giving `2.5` |
| **When casting fails** | Why `int("abc")` gives a `ValueError` |

## 👀 A first look

All four ideas in one small program:

```python
name = input("Your name: ")           # input
price = float(input("Price: "))       # input, then type casting
quantity = int(input("Quantity: "))

total = price * quantity              # operator
print("Hello,", name)                 # output
print("Total:", total)
print("Over 500?", total > 500)
print(type(price), type(quantity))
```

Output, when you type `Asha`, `250` and `3`:

```text
Your name: Asha
Price: 250
Quantity: 3
Hello, Asha
Total: 750.0
Over 500? True
<class 'float'> <class 'int'>
```

---

## ✅ Checklist

- [ ] I can explain why a variable points to a value
- [ ] I know why changing `list2` can also change `list1`
- [ ] I can say when to use `==` and when to use `is`
- [ ] I can work out `2 + 3 * 2 ** 2` without running it
- [ ] I can print a neat number with an f-string, such as `{total:.2f}`
- [ ] I remember that `input()` always gives text, and I cast it before doing maths
- [ ] I can explain why `int("3.5")` fails and how to fix it

---

<div align="center">

[⬅️ Previous: 02 🧠 Introduction to Programming & Python](../02_%F0%9F%A7%A0%20Introduction%20to%20Programming%20%26%20Python) &nbsp;•&nbsp; [Back to the curriculum](../../README.md#phase-1) &nbsp;•&nbsp; [Next: 04 🔀 Control Flow ➡️](../04_%F0%9F%94%80%20Control%20Flow)

</div>
