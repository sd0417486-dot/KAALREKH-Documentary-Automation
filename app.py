
import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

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

language = st.selectbox(
    "Documentary Language",
    ["Hindi", "English"]
)

duration = st.selectbox(
    "Target Duration",
    ["12–15 Minutes", "15–20 Minutes"]
)

if st.button("CREATE DOCUMENTARY PROJECT", type="primary"):

    if not topic.strip():
        st.error("कृपया Documentary Topic लिखें।")

    else:
        st.session_state["topic"] = topic
        st.session_state["language"] = language
        st.session_state["duration"] = duration

        st.success("Documentary Project तैयार है!")

if "topic" in st.session_state:

    st.subheader("PROJECT DETAILS")
    st.write("Topic:", st.session_state["topic"])
    st.write("Language:", st.session_state["language"])
    st.write("Duration:", st.session_state["duration"])

    st.info(
        "AI Research, Fact Checking, Script Generation, "
        "Voiceover, Visual Production और MP4 Rendering "
        "अभी अगले integration चरणों में जोड़े जाएँगे।"
    )

st.divider()
st.subheader("PRODUCTION STATUS")

st.write("Research: Not Connected")
st.write("Fact Checking: Not Connected")
st.write("Hindi Voiceover: Not Connected")
st.write("Cinematic Visuals: Not Connected")
st.write("Video Rendering: Not Connected")

st.caption("KAALREKH Documentary Automation Studio")
