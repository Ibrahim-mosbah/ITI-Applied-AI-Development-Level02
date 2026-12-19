# Task 03 — NLP Text Preprocessing & N-Gram Analysis (SMS Spam)

> **Module:** NLP Concepts  
> **Program:** Applied AI Development: Computer Vision, NLP, LLMs, and RAG Applications (Level 02) — ITI Zagazig

## 🎯 Overview
This notebook ([`T_NLP.ipynb`](./T_NLP.ipynb)) implements a complete, step-by-step **Natural Language Processing (NLP) text preprocessing pipeline** on the classic **SMS Spam Collection** dataset (`spam.csv`, 5,572 messages: `4,825 ham` and `747 spam`), followed by corpus-level **frequency and N-gram analysis**.

## 🧠 Pipeline & Key Concepts
Each raw SMS message passes through a clean, inspectable sequence of transformations:

1. **Exploratory Data Analysis (EDA):** Inspecting dataset shape, column types, and class distribution (`86.6% ham` vs `13.4% spam`).
2. **Case Normalization:** Converting all text to lowercase (`str.lower()`).
3. **Stopwords Removal (Negation-Aware):** Filtering English stopwords with NLTK while explicitly preserving `"not"` so negation meaning is retained.
4. **Punctuation Cleaning:** Stripping non-word punctuation characters using Regular Expressions (`re.sub(r"([^\w\s])", "", ...)`).
5. **Tokenization:** Splitting cleaned strings into word tokens using `nltk.tokenize.word_tokenize`.
6. **Stemming vs. Lemmatization:**
   - `PorterStemmer` for aggressive suffix stripping.
   - `WordNetLemmatizer` for dictionary-accurate base forms.
7. **Token Frequency & N-Gram Extraction:**
   - **Unigrams ($n=1$):** 8,977 unique lemmatized tokens (top tokens: `u`, `call`, `2`, `not`, `get`).
   - **Bigrams ($n=2$):** Common conversational & spam phrases (`(please, call)`, `(call, later)`, `(let, know)`).
   - **4-Grams ($n=4$):** Captures recurring spam templates (e.g., `(private, 2003, account, statement)`).

## 🛠️ Tech Stack
- `pandas`, `numpy`, `re`
- `nltk` (`word_tokenize`, `stopwords`, `PorterStemmer`, `WordNetLemmatizer`, `ngrams`)

## ▶️ How to Run
1. Place `spam.csv` (SMS Spam Collection dataset) in the working directory.
2. Install dependencies:
   ```bash
   pip install pandas numpy nltk
   ```
3. Open [`T_NLP.ipynb`](./T_NLP.ipynb) and run all cells.
