FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV HF_HOME=/app/.cache/huggingface

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install the spaCy English model
RUN python -m spacy download en_core_web_sm

# Download Hugging Face models while building the image.
# The application can then load them in offline mode at runtime.
RUN python -c "from transformers import AutoTokenizer, AutoModelForSeq2SeqLM; m='sshleifer/distilbart-cnn-12-6'; AutoTokenizer.from_pretrained(m); AutoModelForSeq2SeqLM.from_pretrained(m)"
RUN python -c "from transformers import AutoTokenizer, AutoModelForQuestionAnswering; m='distilbert-base-cased-distilled-squad'; AutoTokenizer.from_pretrained(m); AutoModelForQuestionAnswering.from_pretrained(m)"

COPY . .

EXPOSE 10000

CMD ["sh", "-c", "gunicorn --bind 0.0.0.0:${PORT:-10000} --workers 1 --timeout 180 app:app"]