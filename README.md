<p align="center">
  <img src="./assets/banner.jpg" alt="Applied AI Development — ITI Zagazig Summer Code Camp 2026" width="100%" />
</p>

<h1 align="center">Applied AI Development: Computer Vision, NLP, LLMs &amp; RAG Applications (Level 02)</h1>

<p align="center">
  <strong>Information Technology Institute (ITI) — Zagazig Branch • Summer Code Camp 2026 (120 Hours)</strong><br/>
  Completed by <strong>Ibrahim Mosbah Ismail Elsayed</strong> • October 23 – November 30, 2026
</p>

<p align="center">
  <img src="https://img.shields.io/badge/ITI-Zagazig%20Branch-B91C1C?style=for-the-badge" alt="ITI Zagazig" />
  <img src="https://img.shields.io/badge/Program-Applied%20AI%20Level%2002-1E3A8A?style=for-the-badge" alt="Applied AI Level 02" />
  <img src="https://img.shields.io/badge/Duration-120%20Hours-0F766E?style=for-the-badge" alt="120 Hours" />
  <img src="https://img.shields.io/badge/Tasks-7%20Completed-15803D?style=for-the-badge" alt="7 Tasks" />
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
</p>

---

## 📌 About This Repository

This repository is a complete, well-documented portfolio of all **7 practical assignments** completed during the **Information Technology Institute (ITI)** intensive track:

> **Applied AI Development: Computer Vision, NLP, LLMs, and RAG Applications (Level 02) — Summer T 2026 (120 hrs.)**

The tasks follow a progressive engineering journey — starting from **Python Object-Oriented Programming & Advanced Python**, moving through **NLP Preprocessing**, **Unsupervised Topic Modeling (LDA / LSA / NMF)**, **Classical Machine Learning Text Classification**, **End-to-End Arabic NLP with CAMeLBERT & Fine-Tuned AraBERTv02**, and culminating in **Pretrained Transformers, Extractive QA (BERT-SQuAD2), and a Local LLM RAG Pipeline with Ollama (`llama3.2:3b`)**.

---

## 🗂️ Tasks Roadmap & Explanations

Click any task folder below to explore the code, notebooks, methodology, and detailed `README.md` explanation:

| # | Task Directory | Topic & Core Concepts | Key Deliverables & Highlights |
| :---: | :--- | :--- | :--- |
| **01** | [**Task-01-Python-OOP**](./Task-01-Python-OOP) | **Python OOP Fundamentals** — Classes, Encapsulation, `ABC`, Inheritance, `super()`, Polymorphism, `filter`/`sorted` | 6 standalone Python apps: Report Card, Store Discounts, Salary Chain, Library System, Smart Home, & Tournament Bonus |
| **02** | [**Task-02-Advanced-Python**](./Task-02-Advanced-Python) | **Advanced Python** — Custom Iterators (`__iter__`/`__next__`), Generators (`yield`), Decorators, Magic Methods | `Lecture2_Solutions.ipynb`: CountDown, Even & Filter Generators, `@call_counter`, `Product` sorting, `ScoreBoard`, & interactive `EmployeesManager` CLI |
| **03** | [**Task-03-NLP-Preprocessing-Ngrams**](./Task-03-NLP-Preprocessing-Ngrams) | **NLP Text Preprocessing & N-Grams** — Cleaning, Negation-aware Stopwords, Tokenization, Stemming vs. Lemmatization | `T_NLP.ipynb`: Full preprocessing pipeline on 5,572 SMS messages (`spam.csv`) + Unigram, Bigram, and 4-Gram frequency analysis |
| **04** | [**Task-04-Topic-Modeling-LDA-LSA**](./Task-04-Topic-Modeling-LDA-LSA) | **Topic Modeling Fundamentals** — Gensim BoW vs. TF-IDF, LDA vs. LSA, `c_v` Coherence Evaluation | `Task4.ipynb`: Benchmarks 4 model configurations across $k \in [2, 10]$ on BBC News with coherence comparison plots |
| **05** | [**Task-05-Topic-Modeling-Analysis**](./Task-05-Topic-Modeling-Analysis) | **Extended Topic Modeling & Diagnostics** — Dictionary Pruning, $k \in [2, 15]$ Sweep, Coherence Heatmap, Top-Word Inspection | `bbc_task5.ipynb`: Full comparison on 1,000 BBC articles — **LSA+BoW (`0.594`)**, **LDA+TF-IDF (`0.538`)**, multi-chart suite & Coherence Heatmap |
| **06** | [**Task-06-ML-Classification-and-Arabic-NLP**](./Task-06-ML-Classification-and-Arabic-NLP) | **Classical ML + End-to-End Arabic NLP** — Word+Char TF-IDF, 5-Fold CV, Arabic Normalization, CAMeLBERT (POS/NER/Sentiment), NMF, Fine-Tuned AraBERTv02 | **Part 1:** **99.03%** Spam Accuracy (Tuned LogReg) & Book Reviews CV.<br/>**Part 2:** 8,378 Arabic news articles — **82.3%** AraBERTv02 vs **80.8%** Linear SVM, **0.77** NMF Coherence |
| **07** | [**Task-07-LLMs-and-RAG-Pipeline**](./Task-07-LLMs-and-RAG-Pipeline) | **Transformers, Extractive QA & Local RAG** — XLNet Confidence-Gated Sentiment, BERT-SQuAD2 QA, Ollama `llama3.2:3b` Grounded RAG | `LLM_Task.ipynb`: LearnHub AI assistant benchmarking BERT Extractive QA vs. Ollama RAG on answerable & out-of-scope refusal queries |

---

## 🏗️ Repository Structure

```text
ITI-Applied-AI-Development-Level02/
├── README.md
├── .gitignore
├── assets/
│   ├── banner.jpg
│   ├── iti_certificate.jpg
│   └── iti_course_badge.png
├── Task-01-Python-OOP/
│   ├── README.md
│   ├── task1_report_card.py
│   ├── task2_store_discounts.py
│   ├── task3_salary_chain.py
│   ├── task4_library.py
│   ├── task5_smart_home.py
│   └── bounce_tournament.py
├── Task-02-Advanced-Python/
│   ├── README.md
│   └── Lecture2_Solutions.ipynb
├── Task-03-NLP-Preprocessing-Ngrams/
│   ├── README.md
│   └── T_NLP.ipynb
├── Task-04-Topic-Modeling-LDA-LSA/
│   ├── README.md
│   └── Task4.ipynb
├── Task-05-Topic-Modeling-Analysis/
│   ├── README.md
│   └── bbc_task5.ipynb
├── Task-06-ML-Classification-and-Arabic-NLP/
│   ├── README.md
│   ├── ML_Spam_Sentiment.ipynb
│   └── Arabic_NLP.ipynb
└── Task-07-LLMs-and-RAG-Pipeline/
    ├── README.md
    └── LLM_Task.ipynb
```

---

## 🛠️ Tech Stack & Models Used

| Category | Tools, Libraries & Models |
| :--- | :--- |
| **Core Python & Data** | Python 3, NumPy, Pandas, Regular Expressions, Matplotlib, Seaborn |
| **Classical NLP & ML** | NLTK, Scikit-Learn (`TfidfVectorizer`, `CountVectorizer`, `LogisticRegression`, `LinearSVC`, `MultinomialNB`, `NMF`), Gensim (`LDA`, `LSI/LSA`, `CoherenceModel`) |
| **Arabic NLP** | `arabic-reshaper`, `python-bidi`, **CAMeLBERT-MSA** (POS & NER), **CAMeLBERT-DA/Mix** (Sentiment), **XLM-RoBERTa**, **AraBERTv02** (Fine-Tuned with PyTorch AMP) |
| **LLMs & RAG** | Hugging Face `transformers`, PyTorch, **XLNet-SST-2**, **BERT-SQuAD2**, **Ollama (`llama3.2:3b`)** |

---

## 🏆 ITI Course Syllabus & Certificate

<details>
<summary><strong>📜 View Official ITI Certificate (120 Conducted Hours)</strong></summary>
<br/>
<p align="center">
  <img src="./assets/iti_certificate.jpg" alt="ITI Certificate — Ibrahim Mosbah Ismail Elsayed" width="650" />
</p>
</details>

**Covered Curriculum (120 hrs.):**
- Python for Applied AI
- Computer Vision and Pretrained Models
- YOLO Object Detection and Computer Vision Applications
- NLP Concepts & NLP Applications
- LLMs and Generative AI
- RAG Fundamentals & RAG Applications
- Final Project and Demo

---

## 👤 Author

**Ibrahim Mosbah Ismail Elsayed**  
*Applied AI Development Trainee — Information Technology Institute (ITI), Zagazig Branch*
