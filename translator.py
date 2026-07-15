import streamlit as st
from transformers import pipline 

st.set_page_config(page_title="AI Language Translator", Page_icon="🌍")

st.title("🌍 AI Language Translator")
st.write("Translate English into different languages.")

@st.cache_resource
def load_model():
    return pipline (
        "translation",
        model="Helsinki-NLP/opus-mt-en-fr"
    )
Translator = load_model()

Languages = {
    "French":"Helsinki-NLP/opus-mt-en-fr",
    "German":"Helsinki-NLP/opus-mt-en-de",
    "Spanish":"Helsinki-NLP/opus-mt-en-es",
    "Italian":"Helsinki-NPL/opus-mt-en-it",
}

language = st.selectbox(
    "select language",
    list(language.keys())
)

Text = st.text_area("Enter English text ")

if st.button("Translate"):

    with st.spinner("loading model..."):

        translator = pipline(
            "translation",
            model=langages[language]
        )

        result = translator(text)
        st.success(result[0]["translation_text"])