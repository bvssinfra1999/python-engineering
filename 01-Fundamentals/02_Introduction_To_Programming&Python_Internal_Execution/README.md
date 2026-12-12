<div align="center">

# 🧠 02 · Introduction to Programming & Python Internal Execution

**How computers work, what a program is, why languages exist, and what really happens when Python runs your code.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=FFD43B)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![CPython](https://img.shields.io/badge/CPython-Internals-306998?style=for-the-badge)

</div>

---

## 📂 What's in This Folder

| # | Notebook | What You'll Find |
|:-:|----------|------------------|
| 1 | [`1_Introduction_to_Programming.ipynb`](./1_Introduction_to_Programming.ipynb) | Input → process → output, CPU/RAM/storage, binary, what a program is, bugs and error messages, compilers vs interpreters, why Python |
| 2 | [`2_python_execution_model.ipynb`](./2_python_execution_model.ipynb) | Is Python compiled or interpreted? Tokenization, parsing to an AST, bytecode, and execution by the Python Virtual Machine |

> 💡 Run each notebook **top to bottom** with **Shift + Enter**. Some cells raise errors **on purpose**, so you can see how Python behaves.

---

## 🎯 Learning Objectives

By the end of this module you will be able to:

- ✅ Explain the four jobs of every computer: **input, process, output, store**
- ✅ Describe the roles of the **CPU**, **RAM**, and **storage**
- ✅ Explain why everything inside a computer is **0s and 1s**
- ✅ Define a **program** and the rules computers follow when running one
- ✅ Read a Python **error message**: *what* went wrong and *where*
- ✅ Compare **compilers** and **interpreters**
- ✅ Walk through the four stages of **CPython's execution model**
- ✅ Inspect Python **bytecode** with the `dis` module

---

## 1️⃣ Notebook 1: Introduction to Programming

### 🖥️ Part 1: What does a computer actually do?

| Job | What it means | Hardware |
|-----|---------------|----------|
| **Input** | Take information in | Keyboard, mouse, mic, camera |
| **Process** | Calculate, compare, decide | **CPU** |
| **Output** | Send the result out | Screen, speakers, printer |
| **Store** | Remember things | **RAM** (short-term), **storage** (long-term) |

🍳 **The kitchen analogy:** the **CPU** is the chef, **RAM** is the countertop, **storage** is the fridge, and the **program** is the recipe. *Programming = writing the recipe.*

```python
name = input("What is your name?: ")   # INPUT  → stored in RAM
greeting = "Hello, " + name + "!"      # PROCESS → CPU joins the text
print(greeting)                        # OUTPUT → shown on screen
```

### 📜 Part 2: What is a program?

> **A program is a list of exact instructions that a computer follows, in order.**

**Three rules computers follow:**
1. **Order matters:** code runs top to bottom
2. **Exact means exact:** no guessing missing steps
3. **It does what you *wrote*, not what you *meant***

```python
print(total)   # ❌ NameError: 'total' is used before it exists
total = 10
```

```python
print("One")
print("Two")
print(10/0)    # ❌ ZeroDivisionError: execution stops here
print("Three") # never runs
```

🔍 **Reading errors:** start with the **last line** (error type + message), then look for the `---->` arrow that shows **which line** failed.

### 🌐 Part 3: Why do programming languages exist?

CPUs only understand **machine code** (raw 0s and 1s). High-level languages let humans write readable instructions, and a tool translates them down. This is called **abstraction**.

| | **Compiler** (C, C++, Go, Rust) | **Interpreter** (Python, JavaScript) |
|---|---|---|
| Translation happens | All at once, **before** running | **While** running |
| You get | A separate program file (e.g. `.exe`) | Results straight away |
| Speed | Usually faster to run | Usually slower to run |
| Analogy | Translating a whole book | A live interpreter, sentence by sentence |

**Why Python?** Reads almost like English, needs less boilerplate, is interactive, has a huge community, and is used everywhere: web, data science, AI/ML, automation, and cloud.

```python
print("Hello")   # 1 line in Python vs ~5 in C or Java
```

### ✍️ Check Yourself

The notebook ends with self-check questions (with hidden answers) and hands-on exercises, including a debugging exercise that shows Python catches **syntax errors before running any line**.

---

## 2️⃣ Notebook 2: The Python Execution Model

### 🤔 Compiled or Interpreted?

Told as a conversation between Raj and Anjali, the notebook shows that the answer is **both**:

- **CPython** (the reference interpreter, written in C) first **compiles** your code to **bytecode**
- The **Python Virtual Machine (PVM)** then **interprets** that bytecode

| Term | Meaning |
|------|---------|
| **Interpreter** | Any system that runs code without compiling to native machine code first |
| **CPython** | The full Python interpreter, written in C |
| **PVM** | The runtime engine inside CPython that executes bytecode |

### 🐞 Learn by Debugging

Five versions of the same broken cell are fixed one step at a time. This reveals **which errors Python catches first**: syntax errors are reported before any code runs, and runtime errors like `ZeroDivisionError` appear only once the code is valid.

### ⚙️ The 4 Stages of Execution

Using `x = 5 + 3` as the example:

```
 source.py ──▶ 1. Tokenize ──▶ 2. Parse (AST) ──▶ 3. Bytecode (.pyc) ──▶ 4. PVM executes
```

| Stage | Phase | Output |
|:-----:|-------|--------|
| 1 | **Lexical analysis / tokenization** (scanning) | Tokens: `x`, `=`, `5`, `+`, `3` |
| 2 | **Syntax analysis** (parsing) | Abstract Syntax Tree (AST) |
| 3 | **Bytecode compilation** | Platform-independent bytecode, cached as `.pyc` in `__pycache__` |
| 4 | **Execution by the PVM** | Runs the bytecode, manages memory with garbage collection, and enforces the GIL |

### 🔬 See the Bytecode Yourself

```python
import dis

code_obj = compile('x = a + b', '', 'exec')
print(type(code_obj))   # <class 'code'>
dis.dis(code_obj)
```

```
LOAD_NAME   0 (a)
LOAD_NAME   1 (b)
BINARY_OP   0 (+)
STORE_NAME  2 (x)
```

### 📦 What Gets Installed with Python?

- ✅ **Python interpreter (CPython):** parses, compiles, and executes your code
- ✅ **Standard library:** built-in modules such as `re`, `socket`, `http`, `math`, and `statistics`
- ✅ **Bytecode compiler:** produces `.pyc` files in `__pycache__` to speed up later runs

---

## 📋 Module Recap

| Concept | One-line Summary |
|---------|------------------|
| **Computer** | Input → process (CPU) → output, with RAM + storage |
| **Binary** | Everything inside a computer is 0s and 1s |
| **Program** | Exact instructions run top to bottom |
| **Bug / debugging** | A mistake in code / finding and fixing it |
| **Compiler vs interpreter** | Translate everything first vs translate while running |
| **CPython** | Compiles source to bytecode, then the PVM runs it |
| **Execution stages** | Tokenize → parse to AST → compile to bytecode → PVM executes |
| **`dis` module** | Lets you inspect the bytecode Python generates |

---

## 🏭 Production Tip

> Understanding bytecode isn't just trivia. When you're chasing a performance issue, `dis` shows exactly what Python does for each line, and knowing that syntax errors surface **before** execution while runtime errors surface **during** it helps you decide what linters and tests need to catch before code ships.

---

## 📚 References

1. [Internal working of Python (GeeksforGeeks)](https://www.geeksforgeeks.org/internal-working-of-python/)
2. [Execution policy in Python (Medium)](https://medium.com/@rajat01221/execution-policy-in-python-the-math-behind-python-18bd289eb40e)
3. [Python is a compiled language (Eddie Antonio Santos)](https://eddieantonio.ca/blog/2023/10/25/python-is-a-compiled-language/)
4. [`dis`: Disassembler for Python bytecode (Python docs)](https://docs.python.org/3/library/dis.html)

---

<div align="center">

⬅️ [Previous: Anaconda Installation & Virtual Environment Setup](../01_Anaconda_Installation+Virtual_Enviroment_Setup/) &nbsp;·&nbsp; 📁 [Back to Fundamentals](../) &nbsp;·&nbsp; 🏠 [Main Roadmap](../../README.md)

</div>
