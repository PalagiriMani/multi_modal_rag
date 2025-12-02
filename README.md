📘 Qatar Document RAG Chatbot – README
📌 Project Overview

This project is a Retrieval-Augmented Generation (RAG) system built for answering questions from the Qatar IMF PDF document.
The system reads the PDF, extracts all information (text, tables, images, OCR), builds embeddings, stores them in a FAISS vector database, and finally uses a local LLM (Qwen 0.5B via Ollama) to generate answers with citations.

The entire pipeline is designed to work offline, locally, and with low hardware resources.

============================================================

🚀 Features

📄 PDF Ingestion (text, tables, images, OCR)

🔍 Chunking & Summarization of extracted content

🧠 Embedding generation using Sentence Transformers

📦 Vector storage using FAISS

🔎 Efficient chunk retrieval based on user queries

🤖 Local LLM for answer generation (Ollama - Qwen 0.5B)

💬 Streamlit web interface for interactive Q&A

📚 Citations showing exactly which chunks were used

============================================================

🏗️ System Architecture (Simple)

1.PDF → Ingestion

Text extraction (PyMuPDF)

Table extraction (pdfplumber)

Image extraction (PyMuPDF)

OCR extraction (Tesseract)

2.Chunking

Combine all extracted data

Convert into structured chunks

3.Summarization

Each chunk summarized using a small local model

Helps improve answer quality

4.Embedding

SentenceTransformer model embeds all chunks

Stored as vectors in FAISS

5.Retrieval

User question → converted into embedding

FAISS returns top-matching chunks

6.Answer Generation

Local model (Qwen 0.5B)

Generates answer using retrieved summaries

Includes citations

7.Streamlit UI

Clean and simple question–answer interface

============================================================

📂 Project Structure

multi_modal_rag/
│
├── data/
│   ├── raw_docs/                     # Original PDF
│   └── processed_chunks/             # Extracted text, tables, OCR, summaries
│
├── src/
│   ├── ingestion/                    # Extractors
│   ├── embeddings/                   # Embed text
│   ├── vectorstore/                  # FAISS index & search
│   ├── retrieval/                    # Retrieval + summarization
│   ├── generation/                   # Answer generator (LLM)
│   └── app.py                        # Streamlit UI
│
├── venv/                             # Virtual environment
├── requirements.txt
└── README.md

============================================================

⚙️ Installation & Setup
1️⃣ Clone or download project

Place your Qatar PDF in:

data/raw_docs/

2️⃣ Create virtual environment
python -m venv venv
venv\Scripts\activate

3️⃣ Install requirements
pip install -r requirements.txt

4️⃣ Install and run Ollama (for the local LLM)

Download: https://ollama.com/download

Then pull the model:

ollama pull qwen2:0.5b

5️⃣ Run the Streamlit app
streamlit run src/app.py

============================================================

💡 How to Use

1.Open the Streamlit page

2.Type any question based on the PDF

3.Click Get Answer

4.The system:

Retrieves the most relevant chunks

Generates a summarized answer

Shows citations + source snippets

Example questions:

“Summarize Qatar’s main fiscal reforms.”

“Does the document mention inflation?”

“What recommendations does the IMF report include?”


🧪 Example Output

Answer:

"The IMF report highlights Qatar’s fiscal policy goals, including revenue diversification, VAT readiness, human capital development, and maintaining a stable medium-term fiscal framework."
[Cited from Page 48, Page 69]

============================================================

🔚 Conclusion

This project demonstrates a fully functional end-to-end RAG pipeline, including:

Document ingestion

Embedding

Vector search

Local LLM answer generation

Web interface

It is lightweight, easy to run, and works offline — making it ideal for academic, research, and low-resource environments.