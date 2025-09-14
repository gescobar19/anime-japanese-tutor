import streamlit as st
import requests
import json

# ------------------------------
# Function to query Ollama
# ------------------------------
def query_ollama(prompt):
    url = "http://localhost:11434/api/generate"  # ✅ correct endpoint
    data = {
        "model": "gpt-oss:20b",
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(url, json=data)
        # Ollama may send newline-delimited JSON objects
        for line in response.text.splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                parsed = json.loads(line)
                if "response" in parsed:
                    return parsed["response"]
            except json.JSONDecodeError:
                continue
        return "⚠️ No response found in Ollama output."
    except Exception as e:
        return f"❌ Error querying Ollama: {e}"

# ------------------------------
# Streamlit UI
# ------------------------------
st.set_page_config(page_title="Anime Japanese Tutor 🎌", page_icon="🎌", layout="centered")
st.title("🇯🇵 Anime-Powered Japanese Tutor")

tab1, tab2 = st.tabs(["📘 Learn a Word", "🎬 Dialogue Practice"])

# ------------------------------
# Tab 1: Phrase Explainer
# ------------------------------
with tab1:
    word = st.text_input("Enter a Japanese/English word or phrase:")
    if st.button("Teach me!", key="word"):
        prompt = f"""
        You are a Japanese language tutor who teaches with anime examples.
        Explain the word/phrase: "{word}"

        Format:
        1. Kanji/Kana
        2. Romaji
        3. English meaning
        4. Anime-style Example Sentence (Japanese + Romaji + English)
        """
        output = query_ollama(prompt)
        st.write(output)

# ------------------------------
# Tab 2: Dialogue Practice
# ------------------------------
with tab2:
    scenario = st.selectbox("Choose a scenario:", ["Battle", "School", "Romance"])
    if st.button("Generate Dialogue", key="dialogue"):
        prompt = f"""
        You are acting as an anime character to help a student practice Japanese.
        Scenario: {scenario}

        Create a short dialogue (2–3 lines per character).
        Include Japanese, Romaji, and English translation.
        Make it feel like an anime scene.
        """
        output = query_ollama(prompt)
        st.write(output)
