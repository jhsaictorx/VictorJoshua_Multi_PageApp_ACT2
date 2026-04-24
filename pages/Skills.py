import streamlit as st

st.set_page_config(page_title="Skills", page_icon="🥷", layout="wide")


st.markdown("""
    <style>
        .title {
            text-align: center;
            color: #4A90E2;
            font-size: 40px;
            font-weight: bold;
        }
        .subtitle {
            text-align: center;
            color: #7f8c8d;
            margin-bottom: 25px;
        }
        .card {
            background-color: #ffffff;
            padding: 20px;
            border-radius: 12px;
            box-shadow: 0px 4px 10px rgba(0,0,0,0.08);
            text-align: center;
        }
        .skill-name {
            font-weight: bold;
            color: #2C3E50;
        }
    </style>
""", unsafe_allow_html=True)


st.markdown('<p class="title">🥷 My Skills</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Technologies and tools I use to build solutions 🚀</p>', unsafe_allow_html=True)


st.markdown("""
<div class="card">
I am passionate about technology and enjoy creating solutions that make tasks easier and more efficient.
</div>
""", unsafe_allow_html=True)

st.divider()


skills = {
    "🐍 Python": 80,
    "⚡ Streamlit": 85,
    "📊 Data Analysis": 70,
    "🌐 Web Development": 80
}


cols = st.columns(len(skills))

for i, (skill, level) in enumerate(skills.items()):
    with cols[i]:
        st.markdown(f"<div class='skill-name'>{skill}</div>", unsafe_allow_html=True)
        st.progress(level)
        st.caption(f"{level}% proficiency")

st.divider()


st.subheader("🎯 Experience Level")

experience = st.selectbox(
    "Choose your perspective of my experience:",
    ["Beginner", "Intermediate", "Advanced", "Pro"]
)


if experience == "Beginner":
    st.info("🌱 Still learning and building foundational skills.")
elif experience == "Intermediate":
    st.success("⚙️ Comfortable building projects independently.")
elif experience == "Advanced":
    st.success("🚀 Strong skills with real project experience.")
else:
    st.success("🔥 Ready for complex systems and leadership roles!")


st.markdown("""
<br>
<p style='text-align: center; color: gray;'>
✨ Always learning, always improving
</p>
""", unsafe_allow_html=True)