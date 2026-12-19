# Task 01 — Python Object-Oriented Programming (OOP) Fundamentals

> **Module:** Python for Applied AI  
> **Program:** Applied AI Development: Computer Vision, NLP, LLMs, and RAG Applications (Level 02) — ITI Zagazig

## 🎯 Overview
This task builds a solid foundation in **Object-Oriented Programming (OOP)** in Python through six progressive, self-contained scripts. Each script models a real-world domain to practice encapsulation, inheritance, abstraction, polymorphism, and functional utilities (`filter`, `sorted`, `lambda`).

## 🧠 Key Concepts Covered
- **Classes & Objects:** Designing domain entities with clean attributes and methods (`Course`, `Student`, `Book`, `Member`).
- **Abstract Base Classes (`abc.ABC`, `@abstractmethod`):** Enforcing contracts across subclasses (`Product`, `Device`, `Player`).
- **Inheritance & `super()`:** Single and multi-level inheritance chains (`Employee` → `TeamLead` → `Manager`).
- **Polymorphism:** Calling unified interfaces (`discount()`, `status()`, `play_round()`, `total()`) over heterogeneous collections.
- **State Validation & Encapsulation:** Input range checks, borrow limits, availability flags, and protected state (`_on`).
- **Functional Helpers:** Filtering and ranking objects with `filter()`, `sorted()`, and `lambda` expressions.

## 📂 Files & Explanations

| File | Domain / Problem | Core OOP Concepts |
| :--- | :--- | :--- |
| [`task1_report_card.py`](./task1_report_card.py) | **Student Report Card** — Tracks enrolled courses, validates grades (`0–100`), computes GPA, and identifies the top-scoring course. | Composition (`Student` has `Course`s), validation |
| [`task2_store_discounts.py`](./task2_store_discounts.py) | **Store Discount Engine** — Computes category-specific discounts (`Electronics` 10%, `Clothing` 25%, `Food` 0%) and total cart checkout price. | `ABC`, `@abstractmethod`, Polymorphism |
| [`task3_salary_chain.py`](./task3_salary_chain.py) | **Company Payroll Hierarchy** — Calculates total compensation across `Employee` → `TeamLead` (+200/member) → `Manager` (+allowance), sums payroll, and finds top earner. | Multi-level inheritance, `super()`, `sorted()` |
| [`task4_library.py`](./task4_library.py) | **Library Borrowing System** — Manages `Book` availability and `Member` borrow limits, handling borrowing and returning workflows cleanly. | Object interaction, state management |
| [`task5_smart_home.py`](./task5_smart_home.py) | **Smart Home Controller** — Controls `Light` (brightness %) and `AC` (temperature °C) devices with toggle state and filters currently active devices. | `ABC`, Encapsulation (`_on`), `filter()` |
| [`bounce_tournament.py`](./bounce_tournament.py) | **Bonus: Tournament Simulation** — Simulates multi-round difficulty challenges for `Attacker` and `Defender` players, eliminating players with negative scores and printing the final leaderboard. | `ABC`, Polymorphism, `filter()`, `sorted()` |

## ▶️ How to Run
Run any script directly with Python 3:

```bash
python task1_report_card.py
python task2_store_discounts.py
python task3_salary_chain.py
python task4_library.py
python task5_smart_home.py
python bounce_tournament.py
```
