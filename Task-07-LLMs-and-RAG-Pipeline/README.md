# Task 07 — Pretrained Transformers, Extractive QA & Local LLM RAG Pipeline

> **Module:** LLMs, Generative AI & RAG Fundamentals  
> **Program:** Applied AI Development: Computer Vision, NLP, LLMs, and RAG Applications (Level 02) — ITI Zagazig

## 🎯 Overview
This notebook ([`LLM_Task.ipynb`](./LLM_Task.ipynb)) builds and benchmarks three practical AI components for an e-learning platform (**LearnHub**):
1. **Confidence-Thresholded Sentiment Analysis** using **XLNet** (`textattack/xlnet-base-cased-SST-2`).
2. **Extractive Question Answering (QA)** using **BERT SQuAD 2.0** (`deepset/bert-base-cased-squad2`) with impossible-answer handling.
3. **Retrieval-Augmented Generation (RAG)** using a lightweight sentence retriever + a **local LLM (`llama3.2:3b`) served via Ollama**, engineered with strict grounding and hallucination refusal.

Finally, it runs a head-to-head **evaluation harness** comparing **BERT Extractive QA** vs. **Ollama Llama 3.2 RAG** on both **accuracy** (including refusal on out-of-scope questions) and **latency**.

## 🧠 Architecture & Key Concepts

### 1. Sentiment Analysis with Confidence Gating
- Uses Hugging Face `pipeline("text-classification", model="textattack/xlnet-base-cased-SST-2")`.
- Applies a confidence threshold (`min_conf=0.85`): predictions below 85% confidence are routed to `"Uncertain"` instead of guessing blindly.

### 2. Extractive QA (BERT-SQuAD2)
- Uses `deepset/bert-base-cased-squad2` with `handle_impossible_answer=True` and `min_score=0.30`.
- Extracts exact answer spans `(start, end)` directly from the LearnHub knowledge base, or returns `(no answer)` when unanswerable.

### 3. Local RAG Pipeline (Retriever + Ollama `llama3.2:3b`)
- **Knowledge Base Chunking:** Splits the LearnHub policy document into sentence-level facts.
- **Keyword-Overlap Retriever (`retrieve(question, k=3)`):** Tokenizes and ranks the top-3 relevant sentences per query.
- **Grounded Prompting (`temperature=0`):** Instructs `llama3.2:3b` to answer strictly from retrieved facts in one short sentence, or respond with the exact refusal string: `"I don't have this information."`

### 4. Head-to-Head Benchmark (`test_set`)
- Evaluates 8 test questions: **6 answerable** (pricing, free trial, certificate threshold, payment methods, live mentoring, refund window) + **2 unanswerable** (Arabic courses, mobile app) to test hallucination resistance.
- Logs per-question answers, correctness (`is_correct`), overall accuracy, and average inference latency (seconds).

## 🛠️ Tech Stack
- `transformers==4.57.1`, `torch`, `sentencepiece`, `pandas`
- `ollama` running **`llama3.2:3b`** locally

## ▶️ How to Run
1. Open [`LLM_Task.ipynb`](./LLM_Task.ipynb) in Google Colab (GPU recommended) or a local Linux/WSL environment.
2. Run the setup cells to install Python dependencies and Ollama, start `ollama serve`, and pull `llama3.2:3b`.
3. Execute the remaining cells sequentially to run sentiment analysis, BERT QA, Ollama RAG, and the final comparison table.
