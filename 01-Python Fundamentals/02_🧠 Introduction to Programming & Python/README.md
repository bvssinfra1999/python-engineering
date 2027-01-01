
<div align="center">

# 🧠 Introduction to Programming & Python

**Understand what code is and what Python does with it, before you start variables.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=FFD43B)
![Level](https://img.shields.io/badge/Level-Beginner-2EA44F?style=for-the-badge)

</div>

---

## 📖 Notes

📘 **[2.1 Introduction to Programming and Python](./2.1_Introduction_to_Programming_and_Python.pdf)**

| Part | Topics |
|:--|:--|
| **The idea** | What programming is, algorithms, input → process → output, sequence, decision, repetition |
| **The language** | Binary, high-level and low-level languages, compiler and interpreter, why Python |
| **The engine** | What Python installs, scan → parse → bytecode → PVM, the stack, `__pycache__`, which error comes first, Java vs Python, shell, script, notebook |
| **The basics** | Syntax rules, indentation, comments, `print()`, values, simple maths, reading errors |

---

## ⚙️ How Python runs your code

| Stage | What happens |
|:--|:--|
| **1. Source** | Python reads the text in your `.py` file |
| **2. Tokens** | The text is cut into names, numbers and symbols |
| **3. Tree** | The pieces are joined by meaning. Syntax errors are found here. |
| **4. Bytecode** | The tree becomes small, simple instructions |
| **5. PVM** | The Python Virtual Machine carries out each instruction |
| **6. Output** | You see the result |

See it yourself. Save `print(20 + 15)` as `bill.py`, then run:

```bash
python -m tokenize bill.py    # the tokens
python -m ast bill.py         # the tree
python -m dis bill.py         # the bytecode
```

---

## ✅ Checklist

- [ ] I can explain a program in plain steps before I code it
- [ ] I can explain compiler, interpreter, bytecode and PVM
- [ ] I know why a missing bracket stops the whole file, but a division by zero does not
- [ ] I ran the four-mistake experiment and can explain the order of the errors
- [ ] I can use `sep`, `end` and `\n` in `print()`
- [ ] I can read an error message, starting at the last line

---

<div align="center">

[⬅️ Back to the curriculum](../../README.md#phase-1) &nbsp;•&nbsp; [Next: 03 🔤 Variables, Operators, Input/Output & Type Casting ➡️](../03_%F0%9F%94%A4%20Variables,%20Operators,%20Input%20Output%20%26%20Type%20Casting)

</div>
