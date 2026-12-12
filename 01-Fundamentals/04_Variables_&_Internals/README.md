<div align="center">

# 📦 04 · Variables & Internals

**What a variable really is, how Python stores objects in memory, and the `is` trap that fools even experienced developers.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=FFD43B)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![CPython](https://img.shields.io/badge/CPython-Memory_Internals-306998?style=for-the-badge)

</div>

---

## 📂 What's in This Folder

| # | Notebook | What You'll Find |
|:-:|----------|------------------|
| 1 | [`Variables.ipynb`](./Variables.ipynb) | Variables as references, dynamic typing, naming rules, multiple assignment, swapping, `*` unpacking, `id()`, `==` vs `is`, mutable vs immutable, `del`, common errors |
| 2 | [`is_trap&varibales _memory_internals.ipynb`](./is_trap%26varibales%20_memory_internals.ipynb) | Everything is an object, integer interning, stack vs heap, namespaces and frames, pass by object reference, reference counting, garbage collection, CPython memory optimisations |

> 💡 Run each notebook **top to bottom** with **Shift + Enter**. Some cells raise errors **on purpose**. Memory addresses from `id()` will differ on your machine.

---

## 🎯 Learning Objectives

By the end of this module you will be able to:

- ✅ Explain why a Python variable is a **name tag**, not a box
- ✅ Describe **dynamic typing** and **strong typing**
- ✅ Use **multiple assignment**, **swapping**, and **`*` unpacking**
- ✅ Choose correctly between **`==`** (same value) and **`is`** (same object)
- ✅ Predict how **mutable** and **immutable** objects behave when shared
- ✅ Draw a **stack and heap** diagram for any snippet of code
- ✅ Explain how Python frees memory with **reference counting** and the **garbage collector**
- ✅ Avoid the **integer interning trap**

---

## 1️⃣ Notebook 1: Python Variables

### 🏷️ A Variable Is a Name, Not a Box

```python
age = 25
```

1. Python creates an `int` object `25` in memory
2. Python creates the name `age`
3. The name is **bound** (points) to the object

```
  age  ───────►  [ 25 ]   (int object in memory)
```

> **Key idea:** Variables don't *store* values. They *reference* objects. Every object has an **identity**, a **type**, and a **value**.

### 🔄 Dynamic but Strong Typing

```python
x = 10        # x refers to an int
x = "Hello"   # now x refers to a str
```

- **Dynamic:** the type belongs to the **value**, not the name, and no declaration is needed
- **Strong:** Python won't silently mix types, so `"5" + 5` raises a `TypeError`

### ✏️ Assignment Patterns

| Pattern | Code | Result |
|---------|------|--------|
| Multiple values | `a, b, c = 10, 20, 30` | `10 20 30` |
| Same value | `a = b = c = 10` | `10 10 10` |
| Pythonic swap | `a, b = b, a` | Values swapped, no temp variable |
| Unpack the rest | `a, *b = [1, 2, 3, 4, 5]` | `a = 1`, `b = [2, 3, 4, 5]` |
| Unpack the start | `*a, b = [1, 2, 3, 4, 5]` | `a = [1, 2, 3, 4]`, `b = 5` |
| Count mismatch | `a, b, c = 10, 20` | ❌ `ValueError` |

### ⚖️ `==` vs `is`

| Operator | Checks |
|:--------:|--------|
| `==` | Do they have the **same value**? |
| `is` | Are they the **same object** in memory? |

```python
a = [1, 2, 3]
b = [1, 2, 3]
print(a == b)   # True  (same values)
print(a is b)   # False (two different list objects)
```

### 🔐 Mutable vs Immutable

| Immutable (can't change in place) | Mutable (can change in place) |
|---|---|
| `int`, `float`, `bool`, `str`, `tuple`, `frozenset` | `list`, `dict`, `set` |

```python
# Immutable: a new object is created
a = 100
b = a
a = a + 5       # a → 105 (new id), b → 100 (unchanged)

# Mutable: both names see the change
a = [1, 2, 3]
b = a
a.append(4)     # a and b → [1, 2, 3, 4] (same id)
```

### 🗑️ Deleting Variables

```python
del my_name     # removes the NAME; the object is freed once nothing refers to it
print(my_name)  # ❌ NameError
```

### 🚨 Common Errors

| Error | Cause | Example |
|-------|-------|---------|
| `NameError` | Using a name before assigning it (or a typo) | `print(totl)` |
| `SyntaxError` | Invalid name | `2value = 5`, `my-var = 5` |
| `TypeError` | Mixing incompatible types | `"Age: " + 25` |
| `ValueError` | Unpacking count mismatch | `a, b = 1, 2, 3` |

---

## 2️⃣ Notebook 2: The `is` Trap & Memory Internals

### 🧩 Everything Is an Object

There are no C-style primitives in Python. Even `42` is a full object with an identity, a type, and a size:

```python
import sys
x = 42
print(id(x), type(x))    # identity and type
print(sys.getsizeof(x))  # 28 bytes on 64-bit CPython
```

### ⚠️ The Integer Interning Trap

CPython caches integers from **-5 to 256** and reuses them:

```python
a = 100;  b = 100
print(a is b)   # True  → same cached object

a = 1000; b = 1000
print(a is b)   # False → outside the cache range (may vary)
```

> **Rule:** compare values with `==`. Use `is` only for identity checks such as `if value is None:`.

### 🧠 Stack vs Heap

| | **Stack** | **Heap** |
|---|---|---|
| Holds | Function frames, local names/references | The actual objects |
| Size | Small, fixed | Large, grows as needed |
| Order | LIFO | Any order |
| Lifetime | Freed when the function returns | Lives while something refers to it |
| Managed by | Call / return | Reference counting + garbage collector |

> **Golden rule:** objects live on the heap. Variable names are references that point to them.

```
   STACK / NAMESPACE              HEAP
  +---------+               +------------------+
  |   x  ●──┼──────────────►|  int object: 10  |
  +---------+               +------------------+
```

### 🗂️ Namespaces & Frames

| Namespace | Stored In | Inspect With |
|-----------|-----------|--------------|
| Global | A dictionary | `globals()` |
| Local | The function's frame on the call stack | `locals()` |
| Built-in | The `builtins` module | `dir(__builtins__)` |

A frame is **pushed** when a function is called and **popped** when it returns. The local names disappear, but objects survive if something still refers to them.

### 🔁 Rebinding vs Mutating

These three snippets look alike but behave differently:

| Code | `a` | `b` | Why |
|------|-----|-----|-----|
| `a = a + [3]` | `[1, 2, 3]` | `[1, 2]` | `+` creates a **new** list and rebinds `a` |
| `a.append(3)` | `[1, 2, 3]` | `[1, 2, 3]` | Mutates the **same** list |
| `a += [3]` | `[1, 2, 3]` | `[1, 2, 3]` | `+=` on a list mutates **in place** |

*(Each starts with `a = [1, 2]` and `b = a`.)*

### 📨 Pass by Object Reference

```python
def change(x, y):
    x = 100          # rebinding: local only
    y.append(100)    # mutating: visible to the caller

n, lst = 1, [1]
change(n, lst)
print(n, lst)        # 1 [1, 100]
```

> **Rule:** *mutating* an object is visible everywhere. *Rebinding* a name is local.

### ♻️ How Python Frees Memory

1. **Reference counting:** every object tracks how many references point to it. When the count hits 0, it's freed immediately. Inspect it with `sys.getrefcount()`, which reports one extra temporary reference from the call itself.
2. **Cyclic garbage collector:** frees objects that refer to each other and so never reach 0 (`gc.collect()`).

### ⚡ CPython Memory Optimisations

| Optimisation | What It Does |
|--------------|--------------|
| **Small integer caching** | Pre-creates ints from -5 to 256 |
| **String interning** | Reuses short, identifier-like strings; force it with `sys.intern()` |
| **pymalloc** | Fast allocator for small objects using arenas → pools → blocks |

### 🐍 Python vs C

| Concept | C | Python |
|---------|---|--------|
| `x = 10` | Value stored in x's stack slot | `x` refers to an int object on the heap |
| `y = x` | Copies the **value** | Copies the **reference** |
| Freeing memory | Manual (`malloc` / `free`) | Automatic (refcount + GC) |
| Who has the type? | The variable | The **object** |

### 🏋️ Practice Exercises

The notebook includes six exercises: drawing heap diagrams, predicting function-call results, proving shared identity with `id()`, tracking `sys.getrefcount()`, testing the 256/257 interning boundary, and diagramming a function's stack frame.

---

## 📋 Module Recap

| Concept | One-line Summary |
|---------|------------------|
| **Variable** | A name bound to an object, not a container |
| **Dynamic typing** | The object has the type; names can be rebound to any type |
| **`==` vs `is`** | Same value vs same object |
| **Immutable** | "Changing" it creates a new object |
| **Mutable** | Changes in place; every name pointing to it sees the change |
| **Stack / heap** | Frames and names on the stack, all objects on the heap |
| **Assignment** | Never copies an object, only the reference |
| **Memory cleanup** | Reference counting, plus the GC for cycles |
| **Interning** | Small ints and some strings are cached, so never rely on `is` for values |

---

## 🏭 Production Tip

> Shared mutable state is one of the most common sources of real-world bugs. Never use a mutable default argument (`def f(items=[])`); use `None` and create the list inside the function. When you need an independent copy, be explicit with `list.copy()` or `copy.deepcopy()` for nested data. Linters such as `ruff` flag both `is` comparisons with literals and mutable defaults automatically.

---

<div align="center">

⬅️ [Previous: Python Basic Foundations](../03_Python_Baisc_Foundationns/) &nbsp;·&nbsp; 📁 [Back to Fundamentals](../) &nbsp;·&nbsp; 🏠 [Main Roadmap](../../README.md)

</div>
