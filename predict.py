from pathlib import Path

import joblib

from .preprocess import clean_text

model = joblib.load(Path(__file__).parent / "model.pkl")


def inference(text):
    probs = model.predict_proba([clean_text(text)])[0]
    best = probs.argmax()
    return model.classes_[best], float(probs[best])
