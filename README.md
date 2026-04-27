# 🚀 Multimodal RAG with GPT-4 Vision + PDF Images

## 📌 Overview

This project builds a **Multimodal Retrieval-Augmented Generation (RAG)** system that can understand **PDFs containing images, charts, tables, and text**.

Unlike traditional RAG (text-only), this system:

* Converts PDF pages into images
* Uses GPT-4 Vision to extract meaning
* Stores descriptions in a vector store
* Retrieves answers across both text and visual data

👉 This enables AI to understand **documents beyond plain text**

---

## 🧠 How It Works

1. **PDF → Images**

   * Convert each page into an image using `pdf2image`

2. **Image → Description**

   * Use GPT-4 Vision to extract:

     * Text
     * Charts
     * Tables
     * Visual insights

3. **Store in Vector DB**

   * Save extracted content for retrieval

4. **Query**

   * Search and retrieve relevant context
   * Answer user queries

---

## 📂 Project Structure

```bash id="q9m7h3"
multimodal-rag-pdf-gpt4/
│── main.py         # Entry point
│── ingest.py       # PDF processing
│── retriever.py    # Vector store
│── utils.py        # Image helpers
│── requirements.txt
│── README.md
```

---

## ⚙️ Installation

```bash id="1y5f7v"
pip install -r requirements.txt
```

---

## ▶️ Run Project

```bash id="g2h8xk"
python main.py
```

---

## 🧪 Example Query

```bash id="9t7f3n"
"What does the chart in the document show?"
```

---

## 🧾 Example Output

```bash id="5j2x8l"
Page 2:
The chart shows a steady increase in sales from Q1 to Q4, with the highest growth in Q3.
```

---

## 🧠 Real Use Case

If you upload:

* 📊 Financial reports
* 📑 Research papers
* 📈 Business dashboards

👉 This system can:

* Understand charts and graphs
* Extract insights from tables
* Answer complex document queries

---

## 🛠️ Tech Stack

* Python
* OpenAI GPT-4 Vision
* pdf2image
* Pillow
* Simple Vector Store (extendable)

---

## 🔥 Future Improvements

* 🔍 Use FAISS / Pinecone for vector search
* 🧠 Add embeddings for better retrieval
* 🌐 Build Streamlit UI for PDF upload
* 📊 Store structured data from tables
* 🔗 Combine with Graph RAG for deeper context

---

## 💡 Key Idea

> Combine **vision + text understanding**
> to build **next-gen intelligent document search systems**

---

## 📜 License

MIT License
