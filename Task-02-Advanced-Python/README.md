# Task 02 — Advanced Python: Iterators, Generators, Decorators & Magic Methods

> **Module:** Python for Applied AI  
> **Program:** Applied AI Development: Computer Vision, NLP, LLMs, and RAG Applications (Level 02) — ITI Zagazig

## 🎯 Overview
This notebook ([`Lecture2_Solutions.ipynb`](./Lecture2_Solutions.ipynb)) dives into **idiomatic, advanced Python features** essential for writing clean, memory-efficient data and AI pipelines — including custom iteration protocols, lazy generators, function decorators, dunder/magic methods, and a complete interactive CLI application.

## 🧠 Key Concepts Covered
1. **Custom Iterators (`__iter__`, `__next__`, `StopIteration`):** Building stateful iterable objects from scratch.
2. **Generators (`yield`):** Lazy evaluation for memory-efficient streaming of sequences and filtered records.
3. **Decorators (`@decorator`):** Wrapping functions and methods to add cross-cutting behavior (call counting) without modifying core logic.
4. **Magic / Dunder Methods (`__str__`, `__eq__`, `__lt__`, `__gt__`):** Operator overloading to make custom objects printable, comparable, and natively sortable with `.sort()`.
5. **Modular CLI Architecture:** Separating business logic (`EmployeesManager`) from user interaction (`FrontendManager`).

## 📓 Notebook Breakdown (`Lecture2_Solutions.ipynb`)

| Section | Title | What It Implements |
| :--- | :--- | :--- |
| **Task 1** | `CountDown` Iterator | Custom iterator class counting down from `start` to `1` and raising `StopIteration`. |
| **Task 2** | `evens_up_to(n)` Generator | Generator function yielding even numbers up to `n` lazily via `yield`. |
| **Task 3** | `high_earners(employees, threshold)` | Filter generator yielding `(name, salary)` tuples meeting a salary threshold. |
| **Task 4** | `@call_counter` Decorator | Function decorator that tracks total invocations via `wrapper.count`. |
| **Task 5** | `Product` Comparison (Magic Methods) | Implements `__str__`, `__eq__`, `__lt__`, and `__gt__` to compare and sort products by price. |
| **Bonus** | `ScoreBoard` System | Combines a custom sorted iterator (`__iter__`/`__next__`) with the `@call_counter` decorator on `add_player`. |
| **Mini-Project** | `EmployeesManager` CLI | Full menu-driven employee management system supporting **Add**, **Print All**, **Delete by Age Range**, and **Update Salary**. |

## ▶️ How to Run
Open [`Lecture2_Solutions.ipynb`](./Lecture2_Solutions.ipynb) in Jupyter Notebook, JupyterLab, VS Code, or Google Colab and run cells sequentially (no external packages required — pure Python Standard Library).
