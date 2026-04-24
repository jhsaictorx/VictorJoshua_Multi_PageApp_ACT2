import streamlit as st

st.set_page_config(
  
    page_icon="🌐",
    layout="wide"
)


st.markdown("""
    <style>
        .main-title {
            text-align: center;
            color: #4A90E2;
            font-size: 42px;
            font-weight: bold;
        }
        .subtitle {
            text-align: center;
            color: #7f8c8d;
            font-size: 18px;
            margin-bottom: 30px;
        }
        .card {
            background-color: #ffffff;
            padding: 20px;
            border-radius: 12px;
            box-shadow: 0px 4px 10px rgba(0,0,0,0.08);
            text-align: center;
        }
        .highlight {
            color: #E67E22;
            font-weight: bold;
        }
    </style>
""", unsafe_allow_html=True)


st.markdown('<p class="main-title">👋 Welcome to Joshua\'s Portfolio</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Showcasing my journey, skills, and projects in tech 🚀</p>', unsafe_allow_html=True)

st.divider()


st.markdown("""
<div class="card">
Hi! I'm <span class="highlight">Joshua R Victor</span>, a Computer Science student passionate about building simple, useful applications.  
This portfolio is a collection of my work, skills, and experiences as I grow in the field of technology.
</div>
""", unsafe_allow_html=True)

st.divider()


col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="card">
    👤 <h4>About Me</h4>
    Learn more about my background and journey.
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
    💼 <h4>Projects</h4>
    Explore the apps and systems I’ve built.
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
    📊 <h4>Skills</h4>
    Discover the tools and technologies I use.
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="card">
    📞 <h4>Contact</h4>
    Get in touch and connect with me.
    </div>
    """, unsafe_allow_html=True)

st.divider()


st.markdown("""
<div class="card">
💡 <b>This app demonstrates my skills in:</b><br><br>
🐍 Python Programming <br>
🎨 UI Design <br>
⚡ Interactive Web Apps using Streamlit
</div>
""", unsafe_allow_html=True)

st.markdown("""
<br>
<p style='text-align: center; color: gray;'>
✨ Built with passion using Streamlit
</p>
""", unsafe_allow_html=True)