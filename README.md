<!-- ═══════════════════════════ HEADER ═══════════════════════════ -->
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:306998,50:3776AB,100:FFD43B&height=220&section=header&text=Python%20Engineering&fontSize=50&fontColor=ffffff&fontAlignY=38&desc=From%20Basics%20to%20Production&descAlignY=58&descSize=18&animation=fadeIn" width="100%"/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3000&pause=800&color=3776AB&center=true&vCenter=true&width=620&lines=print(%22Hello%2C+World!%22)+%F0%9F%90%8D;Writing+clean%2C+tested%2C+typed+code+%E2%9C%85;Building+APIs+%26+automation+tools+%E2%9A%99%EF%B8%8F;Shipping+Python+to+production+%F0%9F%9A%80;Powering+AI+%26+infrastructure+systems+%F0%9F%A4%96" alt="Typing SVG" />

<br/>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=FFD43B)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)

![Modules](https://img.shields.io/badge/Modules-30-3776AB?style=flat-square)
![Last Commit](https://img.shields.io/github/last-commit/bvssinfra1999/python-engineering?style=flat-square&color=blue)

<br/>

[About](#about) &nbsp;•&nbsp; [Quick start](#quick-start) &nbsp;•&nbsp; [Curriculum](#curriculum) &nbsp;•&nbsp; [Tech stack](#tech-stack)

</div>

---

<a id="about"></a>

## 💡 About

> ### Don't just learn how Python works. Learn how to build software that lasts.

A structured, hands-on path that takes you from your **first variable** to **production-grade systems** you can design, test, package, and deploy.

- 🐍 **Fundamentals done right**: simple words, one topic at a time
- 🧱 **Clean, typed, tested code**: the habits real teams rely on
- 📦 **Packaged and deployable**: Docker, CI/CD, and AWS automation
- 🤖 **Ready for AI**: LLM APIs, RAG, and agents built on solid engineering

### How every module works

<img src="./assets/module-steps.svg" alt="Learn the concept, code runnable examples, practice with exercises, then see how it is done in production" width="100%" />

<br/><br/>

<img src="./assets/journey.svg" alt="Python Engineering journey: basics to production" width="100%" />

---

<a id="quick-start"></a>

## 🚀 Quick start

You need [Python 3.12+](https://www.python.org/downloads/) (or [Anaconda](https://www.anaconda.com/download)), [Git](https://git-scm.com/downloads), and an editor such as [VS Code](https://code.visualstudio.com/).

```bash
# Clone the repository
git clone https://github.com/bvssinfra1999/python-engineering.git
cd python-engineering

# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# Install dependencies and launch Jupyter
pip install -r requirements.txt
jupyter notebook
```

> [!TIP]
> Work through the modules in order. Each one builds on the last.

---

<a id="curriculum"></a>

## 🗺️ Curriculum

<div align="center">

**30 modules. 5 phases. One clear path.**

[![Phase 1](https://img.shields.io/badge/Phase_1-Fundamentals-3776AB?style=for-the-badge&labelColor=1E4568)](#phase-1) [![Phase 2](https://img.shields.io/badge/Phase_2-Core-3776AB?style=for-the-badge&labelColor=1E4568)](#phase-2) [![Phase 3](https://img.shields.io/badge/Phase_3-Advanced-3776AB?style=for-the-badge&labelColor=1E4568)](#phase-3) [![Phase 4](https://img.shields.io/badge/Phase_4-Engineering-3776AB?style=for-the-badge&labelColor=1E4568)](#phase-4) [![Phase 5](https://img.shields.io/badge/Phase_5-Production-FFD43B?style=for-the-badge&labelColor=1E4568)](#phase-5)

</div>


<a id="phase-1"></a>
<img src="./assets/phase-1.svg" alt="Phase 1: Python Fundamentals. Write small, working programs with confidence. Modules 01 – 10." width="100%" />

| # | Module | What you'll find |
|:-:|:--|:--|
| **01** | 🛠️ **[Setup & Environment](./01-setup)** | Python install, Anaconda, Jupyter, VS Code, virtual environments, uv |
| **02** | 🔤 **[Variables & Data Types](./02-data-types)** | `int`, `float`, `str`, `bool`, type conversion |
| **03** | ➕ **[Operators & Expressions](./03-operators)** | Arithmetic, comparison, logical, bitwise |
| **04** | 🔀 **[Control Flow](./04-control-flow)** | `if` / `elif` / `else`, `match`-`case` |
| **05** | 🔁 **[Loops](./05-loops)** | `for`, `while`, `break`, `continue`, `range`, `enumerate` |
| **06** | ✂️ **[Strings in Depth](./06-strings)** | Slicing, methods, f-strings, formatting |
| **07** | 📚 **[Data Structures](./07-data-structures)** | Lists, tuples, sets, dictionaries |
| **08** | 🧮 **[Functions](./08-functions)** | Arguments, `*args` / `**kwargs`, scope, lambda |
| **09** | 📁 **[File Handling](./09-file-handling)** | Read/write, CSV, JSON, `pathlib` |
| **10** | 🚨 **[Error Handling](./10-error-handling)** | `try` / `except` / `finally`, custom exceptions |

<br/>

<a id="phase-2"></a>
<img src="./assets/phase-2.svg" alt="Phase 2: Core &amp; Intermediate Python. Organize code into classes, modules, and packages. Modules 11 – 15." width="100%" />

| # | Module | What you'll find |
|:-:|:--|:--|
| **11** | 🎯 **[Comprehensions](./11-comprehensions)** | List, dict, set, and generator expressions |
| **12** | 📦 **[Modules & Packages](./12-modules-packages)** | Imports, `__init__.py`, project layout |
| **13** | 🧰 **[Standard Library](./13-standard-library)** | `os`, `sys`, `datetime`, `collections`, `itertools`, `re` |
| **14** | 🏛️ **[Object-Oriented Programming](./14-oop)** | Classes, inheritance, polymorphism, dunder methods |
| **15** | 🔄 **[Iterators & Generators](./15-iterators-generators)** | `yield`, lazy evaluation, memory efficiency |

<br/>

<a id="phase-3"></a>
<img src="./assets/phase-3.svg" alt="Phase 3: Advanced Python. Write faster, more expressive code. Modules 16 – 20." width="100%" />

| # | Module | What you'll find |
|:-:|:--|:--|
| **16** | 🎀 **[Decorators & Closures](./16-decorators)** | Function wrappers, `functools`, real use cases |
| **17** | 🚪 **[Context Managers](./17-context-managers)** | `with`, `__enter__` / `__exit__`, `contextlib` |
| **18** | ⏱️ **[Concurrency](./18-concurrency)** | Threading, multiprocessing, `asyncio`, task groups |
| **19** | 🧬 **[Advanced OOP](./19-advanced-oop)** | Dataclasses, ABCs, protocols, metaclasses |
| **20** | 🏎️ **[Performance](./20-performance)** | Profiling, memory, optimization techniques |

<br/>

<a id="phase-4"></a>
<img src="./assets/phase-4.svg" alt="Phase 4: Software Engineering Practices. Make code typed, tested, and maintainable. Modules 21 – 25." width="100%" />

| # | Module | What you'll find |
|:-:|:--|:--|
| **21** | 🏷️ **[Type Hints](./21-type-hints)** | `typing`, mypy, Pydantic models |
| **22** | 🧪 **[Testing](./22-testing)** | pytest, fixtures, parametrization, mocking, coverage |
| **23** | ✨ **[Clean Code & Tooling](./23-clean-code)** | PEP 8, Ruff, Black, pre-commit, SOLID |
| **24** | 📝 **[Logging & Config](./24-logging-config)** | `logging`, structured logs, env vars, settings |
| **25** | 🎁 **[Packaging & Dependencies](./25-packaging)** | `pyproject.toml`, uv/Poetry, publishing to PyPI |

<br/>

<a id="phase-5"></a>
<img src="./assets/phase-5.svg" alt="Phase 5: Building &amp; Shipping to Production. Build real services, automate infrastructure, add AI. Modules 26 – 30." width="100%" />

| # | Module | What you'll find |
|:-:|:--|:--|
| **26** | 🌐 **[APIs with FastAPI](./26-fastapi)** | REST APIs, validation, auth, async endpoints, OpenAPI docs |
| **27** | 🗄️ **[Databases](./27-databases)** | SQL, SQLAlchemy, migrations, Redis |
| **28** | 🐳 **[Docker & CI/CD](./28-docker-cicd)** | Containerizing apps, GitHub Actions pipelines |
| **29** | ⚙️ **[Automation & Infra Scripting](./29-automation)** | CLIs, Boto3 for AWS, scheduling, `subprocess` |
| **30** | 🤖 **[Python for AI](./30-python-for-ai)** | NumPy, Pandas, LLM APIs, embeddings, RAG, tool calling, AI agents |

---

<a id="tech-stack"></a>

## 🛠️ Tech stack

<div align="center">

<img src="https://skillicons.dev/icons?i=python,fastapi,docker,githubactions,postgres,redis,aws,linux,git,vscode" alt="Python, FastAPI, Docker, GitHub Actions, PostgreSQL, Redis, AWS, Linux, Git, VS Code" />

</div>

| Area | Tools |
|:--|:--|
| **🧪 Environment** | ![Anaconda](https://img.shields.io/badge/Anaconda-44A833?style=flat-square&logo=anaconda&logoColor=white) ![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white) ![VS Code](https://img.shields.io/badge/VS_Code-007ACC?style=flat-square) ![uv](https://img.shields.io/badge/uv-261230?style=flat-square&logo=uv&logoColor=white) |
| **✅ Quality** | ![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white) ![mypy](https://img.shields.io/badge/mypy-2A6DB2?style=flat-square) ![Ruff](https://img.shields.io/badge/Ruff-261230?style=flat-square&logo=ruff&logoColor=white) ![Black](https://img.shields.io/badge/Black-000000?style=flat-square) ![pre-commit](https://img.shields.io/badge/pre--commit-B87A00?style=flat-square&logo=precommit&logoColor=white) |
| **🌐 Web & APIs** | ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) ![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white) ![requests](https://img.shields.io/badge/requests-3776AB?style=flat-square) ![httpx](https://img.shields.io/badge/httpx-1E4568?style=flat-square) |
| **🗄️ Data** | ![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-C62A09?style=flat-square&logo=sqlalchemy&logoColor=white) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![Redis](https://img.shields.io/badge/Redis-D82C20?style=flat-square&logo=redis&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white) ![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white) |
| **🚀 Deployment** | ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white) ![AWS Boto3](https://img.shields.io/badge/AWS_Boto3-232F3E?style=flat-square) |
| **🤖 AI** | ![LLM APIs](https://img.shields.io/badge/LLM_APIs-6D4AFF?style=flat-square) ![RAG](https://img.shields.io/badge/RAG-6D4AFF?style=flat-square) ![Vector databases](https://img.shields.io/badge/Vector_databases-6D4AFF?style=flat-square) ![AI agents](https://img.shields.io/badge/AI_agents-6D4AFF?style=flat-square) |

---

<div align="center">

### Babburi Venkata Siva Sai Vardhan

**AI Engineer & Forward Deployed Engineer** · *Infra at the core*

[![GitHub](https://img.shields.io/badge/GitHub-bvssinfra1999-0F172A?style=flat-square&logo=github&logoColor=white)](https://github.com/bvssinfra1999)

⭐ **If this repo helps you, consider giving it a star!** ⭐

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:FFD43B,50:3776AB,100:306998&height=120&section=footer" width="100%"/>

</div>
