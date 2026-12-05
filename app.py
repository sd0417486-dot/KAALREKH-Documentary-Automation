
import os
import streamlit as st
from dotenv import load_dotenv

from engine.research import research_topic
from engine.scriptwriter import generate_script

load_dotenv()

# Read API key securely from Streamlit Secrets
try:
    api_key = st.secrets.get("GEMINI_API_KEY", "")
except Exception:
    api_key = ""

if api_key:
    os.environ["GEMINI_API_KEY"] = api_key

st.set_page_config(
    page_title="KAALREKH Documentary Studio",
    page_icon="⌛",
    layout="wide"
)

st.title("⌛ KAALREKH")
st.caption("UNCOVERING THE PAST. EXPLORING THE TRUTH.")
st.divider()

st.header("DOCUMENTARY STUDIO")

topic = st.text_input(
    "Documentary Topic",
    placeholder="उदाहरण: सिंधु घाटी सभ्यता के रहस्य"
)

language = st.selectbox("Documentary Language", ["Hindi", "English"])
duration = st.selectbox(
    "Target Duration",
    ["12–15 Minutes", "15–20 Minutes"]
)

if st.button("GENERATE DOCUMENTARY SCRIPT", type="primary"):

    if not topic.strip():
        st.error("कृपया Documentary Topic लिखें।")

    elif not api_key:
        st.error("Gemini API Key Streamlit Secrets में सेट नहीं है।")

    else:
        try:
            with st.spinner("AI ऐतिहासिक रिसर्च कर रहा है..."):
                research_result = research_topic(topic)

            if not research_result.get("success"):
                st.error(research_result.get("message", "Research failed."))
            else:
                research_text = research_result["research"]

                with st.spinner("AI Documentary Script लिख रहा है..."):
                    script_result = generate_script(
                        topic,
                        research_text,
                        language,
                        duration
                    )

                if not script_result.get("success"):
                    st.error(script_result.get("message", "Script generation failed."))
                else:
                    st.session_state["research"] = research_text
                    st.session_state["script"] = script_result["script"]
                    st.success("Documentary Research और Script तैयार हैं!")

        except Exception as error:
            st.error(f"Generation Error: {error}")

if "research" in st.session_state:
    st.divider()
    st.subheader("AI RESEARCH")
    st.warning(
        "यह AI-generated research draft है। "
        "ऐतिहासिक दावों और स्रोतों की स्वतंत्र पुष्टि जरूरी है।"
    )
    st.text_area(
        "Research Report",
        st.session_state["research"],
        height=300
    )
    st.download_button(
        "DOWNLOAD RESEARCH",
        st.session_state["research"],
        file_name="kaalrekh_research.txt"
    )

if "script" in st.session_state:
    st.divider()
    st.subheader("DOCUMENTARY SCRIPT")
    st.text_area(
        "Generated Hindi Script",
        st.session_state["script"],
        height=500
    )
    st.download_button(
        "DOWNLOAD DOCUMENTARY SCRIPT",
        st.session_state["script"],
        file_name="kaalrekh_script.txt"
    )

st.divider()
st.caption("KAALREKH Documentary Automation Studio")
