import streamlit as st
!pip install model
import model
from model.predict import inference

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
