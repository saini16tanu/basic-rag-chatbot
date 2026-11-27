# Basic RAG Chatbot (CedarWave Employee Rulebook)

This project reads a PDF (the CedarWave Technologies Employee Rulebook), cuts it into small chunks,
saves them in a Chroma vector database, and finds the best chunks for your question.
Then Gemini writes a short answer in simple words, using only those chunks.
Search uses Chroma's free default embedding. Only the answer step (Gemini) needs an API key.

## Files

- `documents/notess.pdf` - the PDF we search in
- `load_document.py` - loads the PDF page by page
- `clean_document.py` - removes extra new lines and spaces
- `chunk_document.py` - makes chunks of 3 sentences (1 sentence overlap)
- `embeddings.py` - sets up Chroma's default embedding function
- `vector_database.py` - saves the chunks in Chroma and searches the top k chunks
- `cross_encoder.py` - re-ranks the top 10 chunks and keeps the best 3
- `generate_answer.py` - Gemini writes a short answer from the best chunks, with page numbers
- `chatbot.py` - ask questions in the terminal and get an answer
- `evaluation.py` - tests the search with Hit@1, Hit@3, Hit@5 and RR
- `requirements.txt` - the packages you need

## How to run

1. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. Install the packages:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your Gemini API key (free from https://aistudio.google.com/apikey).
   Do this in the terminal only. Never write the key inside a file:
   ```bash
   export GOOGLE_API_KEY=your_key_here
   ```
4. Build the database (the first run downloads a small model, about 80 MB):
   ```bash
   python vector_database.py
   ```
5. Check how good the search is:
   ```bash
   python evaluation.py
   ```
   Type a question and its correct page number(s), like `5` or `6, 11`.
   It shows the retrieved pages, Hit@1, Hit@3, Hit@5 and RR.
   Type `golden` to test the 10 golden questions, or `exit` to stop.
6. Start the chatbot (the first run downloads the re-ranking model). Type `exit` to stop:
   ```bash
   python chatbot.py
   ```

You can also run `load_document.py`, `clean_document.py`, `chunk_document.py`,
`embeddings.py`, `cross_encoder.py` and `generate_answer.py` on their own to see what each step does.
