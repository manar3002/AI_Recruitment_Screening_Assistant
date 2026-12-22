# AI Recruitment Screening Assistant

An automated recruitment assistant built with Python, Gmail API, and local LLMs (Ollama) to screen candidate CVs against job descriptions.

## Features
- **Gmail Integration**: Fetches emails with CV attachments using Gmail API (`OAuth 2.0`).
- **CV Extraction**: Downloads `.pdf` and `.docx` attachments and extracts clean text.
- **AI Matching & Evaluation**: Computes semantic similarity using embeddings (`nomic-embed-text`) and generates structured requirement-by-requirement evaluations (`llama3.2`).

## Setup & Usage
1. Clone the repository and create a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Add your Google Cloud `credentials.json` file to the root directory.
3. Ensure Ollama is running with the required models:
   ```bash
   ollama pull nomic-embed-text
   ollama pull llama3.2
   ```
4. Run the application:
   ```bash
   python main.py
   ```
