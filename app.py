import os
import sys
import streamlit as st
import model
print("Current directory:", os.getcwd())
print("Python path:", sys.path)
print("Files:", os.listdir())


from model.predict import inference
from model.predict import predict
from model.preprocess import preprocess

st.title("Spam Detector")
st.caption("Trained on English SMS messages.")
text = st.text_area("Paste a message")

if st.button("Check"):
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        label, confidence = inference(text)
        show = st.error if label == "spam" else st.success
        show(f"{label.upper()} ({confidence:.1%} confidence)")
