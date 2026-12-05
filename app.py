import streamlit as st
from engine.brief import generate_brief
from engine.project import create_project
from engine.quality import check_project
from engine.workflow import get_workflow

st.set_page_config(page_title="KAALREKH Documentary Studio", page_icon="⌛", layout="wide")

st.title("⌛ KAALREKH")
st.caption("UNCOVERING THE PAST. EXPLORING THE TRUTH. | HISTORY • DOCUMENTARY • UNTOLD STORIES")
st.divider()
st.header("DOCUMENTARY STUDIO")

with st.form("project_form"):
    topic = st.text_input("Documentary Topic", placeholder="उदाहरण: सिंधु घाटी सभ्यता के रहस्य")
    language = st.selectbox("Documentary Language", ["Hindi", "English"])
    duration = st.selectbox("Target Duration", ["12–15 Minutes", "15–20 Minutes"])
    submitted = st.form_submit_button("CREATE PROJECT BRIEF", type="primary")

if submitted:
    if not topic.strip():
        st.error("कृपया Documentary Topic लिखें।")
    else:
        project = create_project(topic, language, duration)
        brief = generate_brief(topic, language, duration)
        project["brief"] = brief
        project["workflow"] = get_workflow()
        result = check_project(topic, brief)
        st.session_state["project"] = project
        st.session_state["brief"] = brief
        st.session_state["quality"] = result
        st.success(f"Project brief तैयार है — ID: {project['project_id']}")

if "brief" in st.session_state:
    st.subheader("PROJECT BRIEF")
    st.text_area("Generated Brief", st.session_state["brief"], height=330)
    st.download_button("DOWNLOAD PROJECT BRIEF", st.session_state["brief"],
                       file_name="kaalrekh_project_brief.txt")
    q = st.session_state["quality"]
    st.subheader("QUALITY CHECK")
    st.write(f"{q['passed_checks']} / {q['total_checks']} planning checks passed")
    st.subheader("PRODUCTION WORKFLOW")
    for item in st.session_state["project"]["workflow"]:
        st.write(f"{item['step']}. {item['name']} — {item['status']}")

st.divider()
st.subheader("ENGINE STATUS")
st.info("यह starter अभी Project Brief और workflow बनाता है। वास्तविक AI research, voice generation, visual generation और MP4 rendering integrations अभी connect नहीं हैं।")
st.write("Research & fact-check: Not connected")
st.write("Hindi voiceover: Not connected")
st.write("Visual generation: Not connected")
st.write("Video editing/rendering: Not connected")
st.caption("सुरक्षा: API keys को GitHub में न डालें। उन्हें deployment secrets/environment variables में रखें।")
