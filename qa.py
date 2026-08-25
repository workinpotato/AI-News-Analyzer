from transformers import AutoModelForQuestionAnswering, AutoTokenizer, pipeline

_qa_pipeline = None
_MODEL_NAME = "distilbert-base-cased-distilled-squad"


def _get_qa_pipeline():
    global _qa_pipeline
    if _qa_pipeline is None:
        tokenizer = AutoTokenizer.from_pretrained(_MODEL_NAME, local_files_only=True)
        model = AutoModelForQuestionAnswering.from_pretrained(_MODEL_NAME, local_files_only=True)
        _qa_pipeline = pipeline(
            "question-answering",
            model=model,
            tokenizer=tokenizer
        )
    return _qa_pipeline

def answer_question(context, question):
    result = _get_qa_pipeline()(
        question=question,
        context=context
    )
    return result["answer"]
