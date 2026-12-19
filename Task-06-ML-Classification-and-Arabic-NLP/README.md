# Task 06 — Text Classification & End-to-End Arabic NLP Pipeline (ML + Transformers)

> **Module:** NLP Applications & Pretrained Transformers  
> **Program:** Applied AI Development: Computer Vision, NLP, LLMs, and RAG Applications (Level 02) — ITI Zagazig

## 🎯 Overview
This task consists of **two comprehensive notebooks** bridging classical Machine Learning text classification and modern Transformer-based **Arabic NLP**:

1. **Part 1 — [`ML_Spam_Sentiment.ipynb`](./ML_Spam_Sentiment.ipynb):** Benchmarking and tuning classical ML classifiers with TF-IDF & Word+Character N-grams on **SMS Spam Detection** and **Book Reviews Sentiment Analysis**.
2. **Part 2 — [`Arabic_NLP.ipynb`](./Arabic_NLP.ipynb):** A complete, end-to-end **Arabic NLP** pipeline on **8,378 Arabic news articles** (`summarizdataset.csv`) covering normalization, RTL visualizations, N-grams, **CAMeLBERT** POS/NER/Sentiment, Topic Modeling (LDA/LSA/NMF), Classical ML, and **Fine-Tuned AraBERTv02**.

---

## 📘 Part 1: Classical ML on Spam & Sentiment (`ML_Spam_Sentiment.ipynb`)

### Key Techniques
- **Custom Text Cleaning:** HTML entity unescaping, currency symbol normalization (`£` → `pound`), negation-preserving stopword removal (keeping `"not"`), and `WordNetLemmatizer`.
- **Feature Engineering (`make_union`):** Combining word unigrams/bigrams (`ngram_range=(1, 2)`) with character n-grams (`analyzer="char_wb", ngram_range=(2, 5)`) and `sublinear_tf=True` to catch obfuscated spam terms (e.g., `fr33`, `txt`, URLs, numbers).
- **Imbalance Handling & Validation:** `class_weight="balanced"`, tuned smoothing `alpha`, and **5-Fold Stratified Cross-Validation** for the small 100-review dataset.

### Results
| Dataset | Best Classical ML Model | Metric | Score |
| :--- | :--- | :--- | :---: |
| **SMS Spam** (5,169 unique msgs) | **Logistic Regression (Tuned, Word+Char TF-IDF)** | Test Accuracy / Macro F1 | **99.03%** / **0.978** |
| **SMS Spam** | Linear SVM (Tuned) | Test Accuracy / Macro F1 | **98.97%** / **0.976** |
| **Book Reviews** (100 reviews, 3 classes) | **Naive Bayes** (5-Fold CV) | CV Accuracy | **70.0%** *(vs. 85% Pretrained RoBERTa)* |

---

## 📗 Part 2: End-to-End Arabic NLP Pipeline (`Arabic_NLP.ipynb`)

### Pipeline Stages
1. **Arabic Normalization & Cleaning:** Stripping diacritics (*tashkeel*) & *tatweel*, unifying letter forms (`أ إ آ → ا`, `ى → ي`, `ة → ه`), custom Arabic stopwords, and RTL chart rendering via `arabic-reshaper` + `python-bidi`.
2. **Corpus & N-Gram Exploration:** 680,953 total tokens, 67,757 unique words, top unigrams/bigrams/trigrams overall and per news category.
3. **POS Tagging & NER (`CAMeLBERT-MSA`):**
   - `CAMeL-Lab/bert-base-arabic-camelbert-msa-pos-msa` → `noun` (7,694), `prep` (3,280), `adj` (3,057), `verb` (2,822).
   - `CAMeL-Lab/bert-base-arabic-camelbert-msa-ner` → `LOC` (1,049), `ORG` (709), `PERS` (619), `MISC` (399).
4. **Sentiment Analysis Ensemble:** Compared **CAMeLBERT-DA**, **CAMeLBERT-Mix**, and **XLM-RoBERTa** on article summaries with agreement heatmap & majority-vote sentiment per category.
5. **Topic Modeling (LDA vs. LSA vs. NMF):** Evaluated at $k \in \{5, 9, 13\}$ on 3,000 articles; **NMF ($k=5$)** achieved the highest coherence (**0.770**), aligning closely with real news categories.
6. **News Category Classification (ML vs. Fine-Tuned AraBERTv02):**
   - Fine-tuned `aubmindlab/bert-base-arabertv02` for 3 epochs with PyTorch AMP (`float16`) on GPU.

### Arabic NLP Summary Results
| Task | Best Approach | Result |
| :--- | :--- | :---: |
| **News Classification (ML)** | Tuned Linear SVM (TF-IDF 1–2 grams) | **80.8% Accuracy** (0.753 Macro F1) |
| **News Classification (Transformer)** | **Fine-Tuned AraBERTv02** (3 epochs) | **82.3% Accuracy** (peak **82.6%** epoch 2) |
| **Topic Modeling** | **NMF** ($k = 5$ topics) | **0.770** `c_v` Coherence |
| **Sentiment (Majority Vote)** | CAMeLBERT-DA + Mix + XLM-RoBERTa | Mostly **Neutral** (expected for news) |

## 🛠️ Tech Stack
- `scikit-learn`, `nltk`, `gensim`, `pandas`, `matplotlib`, `seaborn`
- `transformers`, `torch` (AMP / CUDA), `arabic-reshaper`, `python-bidi`

## ▶️ How to Run
- **Part 1:** Requires `spam.csv` and `book_reviews_sample.csv`.
- **Part 2:** Requires `summarizdataset.csv` and a GPU runtime (e.g., Google Colab T4) for CAMeLBERT & AraBERT fine-tuning.
