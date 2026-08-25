import spacy

nlp = spacy.load("en_core_web_sm")

def extract_keywords(text):

    doc = nlp(text)

    keywords = []

    for token in doc:

        if token.pos_ in ["NOUN", "PROPN"] and not token.is_stop:

            if token.text not in keywords:

                keywords.append(token.text)

    return keywords[:10]