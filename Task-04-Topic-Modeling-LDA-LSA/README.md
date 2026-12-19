# Task 04 — Topic Modeling Fundamentals: LDA vs. LSA on BBC News

> **Module:** NLP Concepts & Unsupervised Text Modeling  
> **Program:** Applied AI Development: Computer Vision, NLP, LLMs, and RAG Applications (Level 02) — ITI Zagazig

## 🎯 Overview
This notebook ([`Task4.ipynb`](./Task4.ipynb)) explores **unsupervised Topic Modeling** on the **BBC News** dataset (`bbc_news.csv`). It systematically benchmarks two foundational topic modeling algorithms — **Latent Dirichlet Allocation (LDA)** and **Latent Semantic Analysis (LSA / LSI)** — across two text representations (**Bag-of-Words** vs. **TF-IDF**) and varying numbers of topics ($k = 2 \dots 10$).

## 🧠 Key Concepts & Methodology
1. **Text Preprocessing:** Lowercasing, punctuation removal via regex, English stopword filtering, NLTK tokenization (`word_tokenize`), and `PorterStemmer`.
2. **Corpus Representations (Gensim):**
   - **Bag-of-Words (BoW):** `corpora.Dictionary` + `doc2bow`.
   - **TF-IDF:** `gensim.models.TfidfModel` weighting frequent-but-uninformative words down.
3. **Model Grid Evaluation ($k \in [2, 10]$):**
   - `LDA + BoW`
   - `LDA + TF-IDF`
   - `LSA + BoW`
   - `LSA + TF-IDF`
4. **Quantitative Evaluation:** Semantic topic quality is measured using Gensim's **`CoherenceModel` (`c_v` coherence)** for every model and topic count.
5. **Visual Comparison:**
   - Line plot comparing **LDA (BoW vs. TF-IDF)** coherence across $k$.
   - Line plot comparing **LSA (BoW vs. TF-IDF)** coherence across $k$.
   - Summary bar chart comparing the **Best LDA** vs. **Best LSA** coherence scores.

## 🛠️ Tech Stack
- `gensim` (`LdaModel`, `LsiModel`, `TfidfModel`, `CoherenceModel`, `corpora`)
- `nltk`, `pandas`, `matplotlib`, `seaborn`

## ▶️ How to Run
1. Place `bbc_news.csv` in the working directory.
2. Install dependencies:
   ```bash
   pip install gensim nltk pandas matplotlib seaborn
   ```
3. Open [`Task4.ipynb`](./Task4.ipynb) and run all cells.
