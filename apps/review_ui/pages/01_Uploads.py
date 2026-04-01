import requests
import streamlit as st

st.title("Uploads")

uploaded = st.file_uploader(
    "Upload media",
    type=["mp4", "mov", "mkv", "wav", "mp3", "m4a"],
)

if uploaded and st.button("Upload"):
    files = {"file": (uploaded.name, uploaded.getvalue(), uploaded.type or "application/octet-stream")}
    response = requests.post("http://localhost:8000/uploads", files=files, timeout=60)
    st.json(response.json())
