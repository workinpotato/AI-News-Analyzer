from transformers import AutoModelForSeq2SeqLM, AutoTokenizer, pipeline

_summarizer = None
_MODEL_NAME = "sshleifer/distilbart-cnn-12-6"


def _get_summarizer():
    global _summarizer
    if _summarizer is None:
        tokenizer = AutoTokenizer.from_pretrained(_MODEL_NAME, local_files_only=True)
        model = AutoModelForSeq2SeqLM.from_pretrained(_MODEL_NAME, local_files_only=True)
        _summarizer = pipeline(
            "summarization",
            model=model,
            tokenizer=tokenizer
        )
    return _summarizer

def summarize_article(article):

    summary = _get_summarizer()(
        article,
        max_length=120,
        min_length=40,
        do_sample=False
    )

    return summary[0]["summary_text"]
