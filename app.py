import streamlit as st
import pickle

model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

st.title("Fake News Detection")

news = st.text_area("News ah Inga Paste pannunga")

if st.button("Check"):
    if news:
        vec = vectorizer.transform([news])
        result = model.predict(vec)[0]
        if result == 1:
            st.success("REAL NEWS ✅")
        else:
            st.error("FAKE NEWS ❌")
    else:
        st.warning("First News ah Type pannunga")
