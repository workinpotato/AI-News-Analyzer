import os

os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")
os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")

from flask import Flask, render_template, request
from summarizer import summarize_article
from sentiment import analyze_sentiment
from keywords import extract_keywords
from ner import extract_entities
from qa import answer_question

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    summary = ""
    sentiment = ""
    keywords = []
    entities = []
    answer = ""

    if request.method == "POST":
        article = request.form["article"]
        question = request.form.get("question", "")

        if article.strip():
            summary = summarize_article(article)
            sentiment = analyze_sentiment(article)
            keywords = extract_keywords(article)
            entities = extract_entities(article)

            if question.strip():
                answer = answer_question(article, question)

    return render_template(
        "index.html",
        summary=summary,
        sentiment=sentiment,
        keywords=keywords,
        entities=entities,
        answer=answer
    )

if __name__ == "__main__":
    app.run(debug=True)
