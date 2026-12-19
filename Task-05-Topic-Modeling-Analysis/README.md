# Task 05 — Extended Topic Modeling & Coherence Heatmap Analysis (BBC News)

> **Module:** NLP Applications & Unsupervised Modeling  
> **Program:** Applied AI Development: Computer Vision, NLP, LLMs, and RAG Applications (Level 02) — ITI Zagazig

## 🎯 Overview
This notebook ([`bbc_task5.ipynb`](./bbc_task5.ipynb)) conducts a comprehensive, publication-style comparative study of **Topic Modeling (LSA vs. LDA)** with **Bag-of-Words vs. TF-IDF** on 1,000 BBC News article descriptions (`bbc_news.csv`). It expands the search space to $k \in [2, 15]$, introduces dictionary pruning, and provides multi-angle visual diagnostics including a **Coherence Heatmap** and extracted top-10 keywords per topic.

## 🧠 Key Concepts & Pipeline
1. **Data Inspection & Preprocessing:** Verified 1,000 non-null descriptions; applied lowercasing, regex punctuation stripping, NLTK stopword removal, tokenization, and `PorterStemmer`.
2. **Feature Engineering (Scikit-Learn & Gensim):**
   - Built dense/sparse `CountVectorizer` (BoW) and `TfidfVectorizer` matrices — shape `(1000, 3871)`.
   - Built a pruned Gensim `Dictionary` (`filter_extremes(no_below=2, no_above=0.5)`) reducing noise to **1,614 high-signal tokens**.
3. **Full Grid Benchmarking ($k = 2 \dots 15$):**
   - Evaluated `LSA + BoW`, `LSA + TF-IDF`, `LDA + BoW` (`passes=10`), and `LDA + TF-IDF` (`passes=10`) using `c_v` topic coherence.
4. **Rich Visualizations:**
   - Dedicated line plots for LSA (`BoW vs. TF-IDF`) and LDA (`BoW vs. TF-IDF`).
   - Unified 4-model coherence comparison plot.
   - Bar chart of peak coherence per configuration.
   - **Coherence Heatmap** (`Model × Number of Topics`) for at-a-glance comparison.
5. **Qualitative Topic Inspection:** Displayed the top 10 words for every discovered topic from the best LDA and best LSA configurations.

## 📊 Experimental Results Summary

| Model Configuration | Optimal Topics ($k$) | Best Coherence (`c_v`) |
| :--- | :---: | :---: |
| **LSA + BoW** | `2` | **0.5940** |
| **LDA + TF-IDF** | `14` | **0.5384** |
| **LDA + BoW** | `11` | **0.4643** |
| **LSA + TF-IDF** | `6` | **0.4478** |

## 🛠️ Tech Stack
- `gensim`, `scikit-learn`, `nltk`, `pandas`, `matplotlib`, `seaborn`

## ▶️ How to Run
1. Place `bbc_news.csv` in `/content/bbc_news.csv` (Colab) or update the path for local execution.
2. Install dependencies:
   ```bash
   pip install gensim nltk scikit-learn pandas matplotlib seaborn
   ```
3. Open [`bbc_task5.ipynb`](./bbc_task5.ipynb) and run all cells.
