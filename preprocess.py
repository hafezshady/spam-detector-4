import re


def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\.\S+", " url ", text)
    return re.sub(r"\s+", " ", text).strip()
