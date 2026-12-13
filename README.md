# RAG-Based Dataset Chatbot

A Retrieval-Augmented Generation chatbot that answers questions using only records retrieved from a supplied CSV/JSON FAQ dataset.

## Architecture

User question -> Sentence Transformer embedding -> FAISS similarity search -> relevant FAQ records -> Groq LLM with restricted context -> grounded answer -> Streamlit UI.

## Technology stack

- Python
- Pandas
- Sentence Transformers (`all-MiniLM-L6-v2`)
- FAISS (`IndexFlatIP` with normalized embeddings)
- Groq API
- Streamlit

## Dataset format

The included `data/college_faq.csv` is **illustrative demo data**, not verified information about a real college. Replace it with a public dataset or data you are authorized to use. Keep the columns exactly `Question` and `Answer`. JSON with the same keys is also supported by the loader.

## Setup (Windows PowerShell)

1. Install Python 3.10 or newer and VS Code.
2. Open this folder in VS Code.
3. Create a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal, then activate again.

4. Install dependencies:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

5. Copy `.env.example` to `.env`, then add your Groq API key. Obtain a key from the Groq developer console. Set `GROQ_MODEL` to a model currently available to your account.
6. Run:

   ```powershell
   streamlit run app.py
   ```

7. Streamlit prints a local URL, usually `http://localhost:8501`. Open it in your browser.

## Important implementation notes

- The loader removes blank rows and duplicate question/answer pairs.
- Each FAQ row becomes one searchable document.
- Sentence Transformers embeds both documents and questions using the same model.
- Embeddings are normalized; FAISS inner-product scores therefore represent cosine similarity.
- The retrieval threshold is initially `0.30`. This is a starting value, not a universal truth. Tune it using your own test dataset and record the chosen value in your report.
- The LLM receives only retrieved records and a restrictive system prompt. A prompt alone cannot mathematically guarantee zero hallucinations; test every response and keep the threshold conservative.
- The first model download requires internet access. Groq calls also require internet access and a valid API key.

## Suggested test questions

Use questions whose answers are actually present in your chosen dataset, paraphrases of them, and questions that are definitely absent. Do not assume the illustrative sample rows describe a real institution.

## Troubleshooting

- `GROQ_API_KEY is missing`: create `.env` in the project root and add the key.
- Model not found / unavailable: update `GROQ_MODEL` to a currently supported model in your Groq account.
- FAISS installation issue: use a supported 64-bit Python version and install in a fresh virtual environment.
- Weak retrieval: inspect source records and similarity scores; tune threshold and top-k using test cases.
- Missing dataset columns: rename the CSV headers to `Question` and `Answer`.

## Submission

Include the dataset, all Python source files, `requirements.txt`, README, screenshots, and a completed test report. Never commit `.env` or API keys.
