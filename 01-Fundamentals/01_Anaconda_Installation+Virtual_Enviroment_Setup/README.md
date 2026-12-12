<div align="center">

# 🛠️ 01 · Anaconda Installation & Virtual Environment Setup

**Install Anaconda, create an isolated environment, and run your first Python program in Jupyter Notebook.**

![Anaconda](https://img.shields.io/badge/Anaconda-44A833?style=for-the-badge&logo=anaconda&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=FFD43B)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)

</div>

---

## 📂 What's in This Folder

| File | Type | What You'll Find |
|------|:----:|------------------|
| [`1.1_notes_Installation_and_Hello_world.pdf`](./1.1_notes_Installation_and_Hello_world.pdf) | 📘 Notes | Step-by-step guide: installing Anaconda, creating a conda environment, running Hello World |
| [`HelloWorld+Intro_to_Jupyter_Notebook.ipynb`](./HelloWorld+Intro_to_Jupyter_Notebook.ipynb) | 💻 Notebook | First program, how notebooks and kernels work, code cells, Markdown cells, checkpoints |

---

## 🎯 Learning Objectives

By the end of this module you will be able to:

- ✅ Install **Anaconda** on Windows and verify it from the command prompt
- ✅ Explain **why virtual environments matter** and create one with `conda`
- ✅ Launch **Jupyter Notebook** and run `print("Hello, World!")`
- ✅ Understand the difference between a **virtual environment** and a **Jupyter kernel**
- ✅ Use **code cells**, **Markdown cells**, and **checkpoints** effectively

---

## 💻 System Requirements

- Windows laptop
- 8 GB RAM minimum (recommended)

---

## 🪜 The 3-Step Approach

### 1️⃣ Install Anaconda

Anaconda is a free, open-source Python distribution widely used for data science, machine learning, and AI.

1. Download it from **[anaconda.com/download](https://www.anaconda.com/download)** (you can skip registration).
2. Right-click the installer → **Run as administrator** and follow the prompts.
3. Verify the install by opening a command prompt and running:

```bash
conda
```

> ⚠️ **Troubleshooting:** If `conda` isn't recognised, add Anaconda to your `PATH` environment variable. If the installer fails, temporarily turn off Windows Security / antivirus and try again.

### 2️⃣ Create a Virtual Environment

A virtual environment is an isolated space with its own Python version and packages, so projects don't interfere with each other or with the system Python.

**Why use one?**
- Work on multiple projects with different dependencies
- Keep the system Python clean
- It's standard engineering practice

```bash
# Create an environment with a specific Python version
conda create --name helloworld python=3.10

# Activate it
conda activate helloworld

# Install packages
conda install numpy pandas matplotlib

# List all environments
conda env list

# Deactivate when done
conda deactivate
```

### 3️⃣ Run "Hello, World!" in Jupyter

```bash
# Install Jupyter (inside your activated environment)
conda install jupyter

# Launch it
jupyter notebook
```

In the browser, click **New → Python 3** (or your environment's kernel), then run:

```python
print("Hello, World!")
```

Press **Shift + Enter** to execute. 🎉

---

## 📓 Notebook Highlights

The notebook goes beyond Hello World and covers:

| # | Topic | Key Takeaway |
|:-:|-------|--------------|
| 1 | **What are Jupyter Notebooks?** | An interactive environment to write code, document insights, and visualise data in one place |
| 2 | **How Notebooks Work** | Cell → Kernel executes → output appears below the cell |
| 3 | **Kernels** | The computational engine behind the notebook; `ipykernel` runs Python but doesn't contain Python itself |
| 4 | **Code Cells** | Run with `Ctrl+Enter` / `Shift+Enter`; install packages with `!pip` or `!conda` |
| 5 | **Markdown Cells** | `Esc + M` to convert; headings, lists, links, quotes, LaTeX, and HTML |
| 6 | **Checkpoints** | One saved restore point per notebook: *File → Revert to Checkpoint* |

### 🔍 Virtual Environment vs Jupyter Kernel

| Concept | Virtual Environment (`venv`, `conda`) | Jupyter Kernel |
|---------|---------------------------------------|----------------|
| **What it is** | An isolated Python environment with its own packages and version | A bridge that tells Jupyter which Python to run code with |
| **Purpose** | Isolate dependencies per project | Execute notebook code with a specific interpreter |
| **Includes Python?** | ✅ Yes | ❌ No |

### 🐞 Check Which Python Your Notebook Is Using

```python
import sys
print(sys.executable)   # path to the active interpreter
print(sys.version)      # Python version
```

> **Not seeing your environment's name in the path?**
> 1. Close the command prompt and open a fresh one
> 2. `conda activate helloworld`
> 3. `conda install notebook`
> 4. `jupyter notebook`
> 5. Re-run the cell above; it should now point to your environment

---

## ⌨️ Quick Reference

| Action | Shortcut / Command |
|--------|--------------------|
| Run cell | `Shift + Enter` or `Ctrl + Enter` |
| Convert to Markdown cell | `Esc` then `M` |
| Install a package from a cell | `!pip install numpy` or `!conda install numpy -y` |
| Restore last save | File → Revert to Checkpoint |

---

## 🏭 Production Tip

> Never install project packages into your base Anaconda environment. Create **one environment per project**, pin the Python version, and export it (`conda env export > environment.yml`) so anyone, including your CI pipeline, can reproduce it exactly.

---

<div align="center">

⬅️ [Back to Fundamentals](../) &nbsp;·&nbsp; 🏠 [Main Roadmap](../../README.md)

</div>
