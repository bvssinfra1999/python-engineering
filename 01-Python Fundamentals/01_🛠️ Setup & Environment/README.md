
<div align="center">

# 🛠️ Setup & Environment

**Go from a new laptop to a working Python setup, and run your first program.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=FFD43B)
![uv](https://img.shields.io/badge/uv-261230?style=for-the-badge&logo=uv&logoColor=white)
![VS Code](https://img.shields.io/badge/VS_Code-007ACC?style=for-the-badge)
![Anaconda](https://img.shields.io/badge/Anaconda-44A833?style=for-the-badge&logo=anaconda&logoColor=white)
![Google Colab](https://img.shields.io/badge/Google_Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)

[Notes](#notes) &nbsp;•&nbsp; [Pick a setup](#pick) &nbsp;•&nbsp; [Quick start](#quick-start) &nbsp;•&nbsp; [Files](#files) &nbsp;•&nbsp; [Fix errors](#errors)

</div>

---

## 🎯 What you will learn

- How hardware, the operating system and software work together to run Python
- How to run Python in Google Colab, Anaconda, or VS Code with uv
- What a virtual environment is, and why each project should have its own
- How to run a `.py` file and a `.ipynb` notebook
- The terminal commands you need every day

---

<a id="notes"></a>

## 📖 Notes

Read them in this order.

| # | Notes | What it covers |
|:-:|:--|:--|
| **1.1** | 📘 **[How Computers Run Python](./1.1_How_Computers_Run_Python_Google_Collab_Hello_World.pdf)** | Hardware, operating system, terminal, Google Colab, Hello World |
| **1.2** | 📗 **[Anaconda Installation](./1.2_Anaconda_notes_Installation_and_Hello_world.pdf)** | Installing Anaconda, conda environments, Jupyter Notebook |
| **1.3** | 📙 **[Set Up VS Code and uv](./1.3_Set_Up_VS_Code_and_uv.pdf)** | VS Code, Python extension, uv, local and shared environments, fixing errors |

---

<a id="pick"></a>

## 🧭 Pick a setup

You only need **one** to begin.

| Setup | Best for | Install needed? | Notes |
|:--|:--|:-:|:-:|
| **Google Colab** | Trying Python right now | No | 1.1 |
| **Anaconda** | Notebooks, with data packages included | Yes, 5 GB or more | 1.2 |
| **VS Code + uv** ⭐ | Real projects, scripts and apps | Yes, small | 1.3 |

---

<a id="quick-start"></a>

## 🚀 Quick start

### Option 1: Google Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/bvssinfra1999/python-engineering/blob/main/01-Python%20Fundamentals/01_%F0%9F%9B%A0%EF%B8%8F%20Setup%20%26%20Environment/GCL_Hello_World.ipynb)

Open the notebook, click the first cell and press **Shift + Enter**.

### Option 2: VS Code + uv

**1. Install [VS Code](https://code.visualstudio.com/download)** and add the **Python** extension by Microsoft.

**2. Install uv.**

```bash
# Windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**3. Open a new terminal**, then create a project and run it.

```bash
uv init my-first-project --python 3.12
cd my-first-project
uv run main.py
```

### Option 3: Anaconda

Install [Anaconda](https://www.anaconda.com/download), open **Anaconda Prompt** (Windows) or a terminal, and run:

```bash
conda create -n learn-python python=3.12
conda activate learn-python
python --version
```

### Run the example code

After cloning this repository, open a terminal in this folder and run:

```bash
uv run code/first_python.py      # with uv
python code/first_python.py      # with an active conda environment
```

You should see:

```text
Hello World!
Being consistent in what you do brings more than getting motivated once.
```

---

## 🔁 conda and uv side by side

| Task | conda | uv |
|:--|:--|:--|
| Create an environment | `conda create -n learn python=3.12` | `uv venv --python 3.12` |
| Activate (Windows) | `conda activate learn` | `.venv\Scripts\activate` |
| Activate (macOS / Linux) | `conda activate learn` | `source .venv/bin/activate` |
| Add a package | `conda install pandas` | `uv pip install pandas` |
| Run a file | `python file.py` | `uv run file.py` |
| Leave the environment | `conda deactivate` | `deactivate` |

---

<a id="files"></a>

## 📂 Files in this module

| File | What it is |
|:--|:--|
| 📓 [`GCL_Hello_World.ipynb`](./GCL_Hello_World.ipynb) | Hello World notebook for Google Colab |
| 🐍 [`code/first_python.py`](./code/first_python.py) | First Python script |
| 🐍 [`code/trial.py`](./code/trial.py) | Small practice script that prints numbers |
| ⚡ [`UV-Commands-1.txt`](./UV-Commands-1.txt) | uv: create, activate and run, plus notebook kernels |
| 🐼 [`Traditional-Commands-1.txt`](./Traditional-Commands-1.txt) | The same tasks with conda |
| 💻 [`os_command_cheat_sheet.txt`](./os_command_cheat_sheet.txt) | Folder and file commands for Windows, macOS and Linux |
| 🔗 [`software list.txt`](./software%20list.txt) | Official download links |

---

<a id="errors"></a>

## 🩹 Fix common errors

| Problem | Try this |
|:--|:--|
| `uv` or `conda` is not recognized | Close the terminal and open a new one. For conda on Windows, use **Anaconda Prompt**. |
| VS Code uses the wrong Python | Press **Ctrl + Shift + P**, choose **Python: Select Interpreter**, and pick your environment |
| Notebook is stuck on "Detecting kernels" | Activate your environment and install `ipykernel` with `uv pip install ipykernel` or `conda install ipykernel` |
| `ModuleNotFoundError` | The package is not in this environment. Activate the right one and install it there. |
| "Running scripts is disabled" in PowerShell | Use Command Prompt, or skip activation with `uv run` |

> [!WARNING]
> `rmdir /s /q` and `rm -rf` in the cheat sheet delete a folder **permanently**, without asking. Check the folder name twice.

---

## ✅ Checklist

- [ ] I can explain what the CPU, RAM and storage do
- [ ] I ran Hello World in Google Colab
- [ ] I installed VS Code with uv, or Anaconda
- [ ] I created and activated a virtual environment
- [ ] I ran `first_python.py` in the terminal

---

<div align="center">

[⬅️ Back to the curriculum](../../README.md#phase-1) &nbsp;•&nbsp; [Next: 02 🧠 Introduction to Programming & Python ➡️](../02_%F0%9F%A7%A0%20Introduction%20to%20Programming%20%26%20Python)

</div>
