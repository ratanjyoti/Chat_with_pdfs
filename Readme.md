# 📚 BookChat — AI Literature Assistant

> Chat with classic novels and your own PDFs using Gemini AI + RAG

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-FF4B4B?style=flat-square&logo=streamlit)
![LangChain](https://img.shields.io/badge/LangChain-0.x-1C3C3C?style=flat-square)
![Gemini](https://img.shields.io/badge/Google_Gemini-2.5_Flash-4285F4?style=flat-square&logo=google)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## ✨ Features

- **📖 Classic Literature Library** — 20+ curated public domain books (Jane Austen, Sherlock Holmes, Dracula, Jules Verne, and more)
- **🔍 Gutenberg Search** — Search and instantly load any of 70,000+ free books from [Project Gutenberg](https://www.gutenberg.org)
- **📄 PDF Upload** — Upload your own PDF documents and chat with them
- **💬 Split-Screen Reader** — Chat on the left, view book info on the right — just like AskYourPDF
- **🤖 Gemini 2.5 Flash AI** — Powered by Google's latest model for accurate, context-aware answers
- **🧠 RAG Pipeline** — Retrieval-Augmented Generation with FAISS vector search + HuggingFace embeddings
- **💡 Suggested Questions** — Auto-generated questions for every book to get you started
- **🎨 Beautiful UI** — Clean editorial light theme with Gutenberg-style book covers

---

## 🖥️ Screenshots

| Books Library | Split-Screen Reader |
|---|---|
| AskYourPDF-style 2-column grid with cover art | Chat left · Book info right |

---

## 🏗️ Project Structure

```
📁 code/
├── app.py                  # Main Streamlit app + page router
├── ui.py                   # All UI components (library, reader, search, sidebar)
├── books.py                # Curated book list with metadata
├── book_loader.py          # Download + clean Gutenberg books
├── gutenberg_search.py     # Gutendex API search integration
├── htmlTemplates.py        # Welcome card + message templates
├── styles.css              # Full bright-mode design system
└── .env                    # API keys (not committed)
```

---

## ⚙️ Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | Streamlit |
| **AI Model** | Google Gemini 2.5 Flash (`gemini-2.5-flash`) |
| **LLM Framework** | LangChain |
| **Vector Store** | FAISS (local) |
| **Embeddings** | HuggingFace `all-MiniLM-L6-v2` |
| **PDF Parsing** | PyPDF2 |
| **Book Source** | Project Gutenberg via Gutendex API |

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/bookchat.git
cd bookchat/code
```

### 2. Create a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up your API key

Create a `.env` file in the `code/` directory:

```env
GOOGLE_API_KEY=your_google_gemini_api_key_here
```

Get your free Gemini API key at [Google AI Studio](https://aistudio.google.com/app/apikey).

### 5. Run the app

```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`

---

## 📦 Requirements

Create a `requirements.txt` with:

```txt
streamlit
langchain
langchain-google-genai
langchain-community
langchain-huggingface
langchain-classic
faiss-cpu
PyPDF2
sentence-transformers
python-dotenv
requests
```

---

## 📖 How It Works

```
User selects a book / uploads PDF
        │
        ▼
Book text downloaded from Gutenberg
        │
        ▼
Text split into 5000-char chunks (500 overlap)
        │
        ▼
Chunks embedded with all-MiniLM-L6-v2
        │
        ▼
Embeddings stored in FAISS vector index
        │
        ▼
User asks a question
        │
        ▼
Top-4 relevant chunks retrieved (similarity search)
        │
        ▼
Chunks + question sent to Gemini 2.5 Flash
        │
        ▼
Answer returned in the chat panel
```

---

## 📚 Included Books

The library includes 20 handpicked classics across 9 genres:

| Genre | Books |
|---|---|
| **Romance** | Pride and Prejudice, Sense and Sensibility, Emma |
| **Mystery** | The Adventures of Sherlock Holmes, The Hound of the Baskervilles |
| **Horror** | Frankenstein, Dracula, Dr Jekyll and Mr Hyde |
| **Adventure** | Treasure Island, The Count of Monte Cristo, Around the World in 80 Days |
| **Sci-Fi** | The Time Machine, The War of the Worlds |
| **Drama** | Great Expectations, A Tale of Two Cities, Huckleberry Finn |
| **Philosophical** | The Picture of Dorian Gray |
| **Satire** | Candide |
| **Mythology** | Metamorphoses |

Plus search access to **70,000+ more** via Project Gutenberg.

---

## 🗂️ Pages & Navigation

| Page | Description |
|---|---|
| **📖 Books Library** | Browse curated classics with Gutenberg-style cover art. Filter by genre or author. Search within the library. |
| **🔍 Search Gutenberg** | Live search against the full Gutenberg catalogue. Load any result with one click. |
| **📄 Upload PDF** | Upload your own PDF documents. Supports multiple files. |
| **💬 Reader** | Split-screen: chat with the AI on the left, book info panel on the right. |

---

## 🔧 Configuration

### Changing the AI model

In `app.py`, find `get_chain()` and update the model name:

```python
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",   # change this
    temperature=0.3             # 0 = deterministic, 1 = creative
)
```

### Changing chunk size

In `app.py`, find `get_text_chunks()`:

```python
splitter = RecursiveCharacterTextSplitter(
    chunk_size=5000,    # characters per chunk
    chunk_overlap=500   # overlap between chunks
)
```

Larger chunks = more context per answer but slower. Smaller = faster but may miss context.

### Adding more books

In `books.py`, add entries to the `books` list:

```python
{
    "title": "Moby Dick",
    "author": "Herman Melville",
    "year": "1851",
    "genre": "Adventure",
    "emoji": "🐋",
    "description": "The obsessive quest of Captain Ahab to hunt the white whale.",
    "url": "https://www.gutenberg.org/files/2701/2701-0.txt"
}
```

---

## ⚠️ Known Limitations

- **FAISS is local and single-book** — only one book is indexed at a time. Switching books re-indexes automatically.
- **Gutenberg plain text only** — the app downloads `.txt` files. Books without a plain text version won't load from search.
- **Long books take time** — a full novel (e.g. War and Peace) may take 30–60 seconds to download and index on first load. Subsequent loads are cached.
- **Answers are context-bound** — the AI only answers from the loaded book text. It will not use outside knowledge.

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first.

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/my-feature`)
3. Commit your changes (`git commit -m 'Add my feature'`)
4. Push to the branch (`git push origin feature/my-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

All books are sourced from [Project Gutenberg](https://www.gutenberg.org) and are in the public domain.

---

## 🙏 Acknowledgements

- [Project Gutenberg](https://www.gutenberg.org) — 70,000+ free public domain books
- [Gutendex API](https://gutendex.com) — Free Gutenberg search API
- [Google Gemini](https://deepmind.google/technologies/gemini/) — AI model
- [LangChain](https://langchain.com) — LLM framework
- [Streamlit](https://streamlit.io) — Web app framework
- [FAISS](https://faiss.ai) — Vector similarity search

---

<div align="center">
  Built with ❤️ using Streamlit + LangChain + Google Gemini
</div>