# AI News Analyzer

A Flask web app that analyzes pasted news articles with:

- Extractive summarization
- Sentiment analysis
- Keyword extraction
- Named-entity recognition
- Question answering

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m spacy download en_core_web_sm
python app.py
```

Then open `http://127.0.0.1:5000` in your browser.
