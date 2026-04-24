import streamlit as st

st.set_page_config(page_title="My Projects", page_icon="💼", layout="wide")


st.markdown("""
    <style>
        .title {
            text-align: center;
            color: #4A90E2;
            font-size: 40px;
            font-weight: bold;
        }
        .card {
            background-color: #ffffff;
            padding: 20px;
            border-radius: 12px;
            box-shadow: 0px 4px 10px rgba(0,0,0,0.08);
            margin-bottom: 15px;
        }
        .project-title {
            color: #2C3E50;
            font-size: 20px;
            font-weight: bold;
        }
        .desc {
            color: #555;
        }
        .stButton>button {
            background-color: #4A90E2;
            color: white;
            border-radius: 8px;
            width: 100%;
        }
    </style>
""", unsafe_allow_html=True)


st.markdown('<p class="title">💼 My Projects</p>', unsafe_allow_html=True)


projects = [
    {"name": "📊 Sales Dashboard", "desc": "Analyzed business sales data and visualized trends."},
    {"name": "🎓 Student Manager", "desc": "CRUD system to manage student records efficiently."},
    {"name": "🌦 Weather App", "desc": "Displays real-time weather using API integration."}
]


cols = st.columns(3)

for i, proj in enumerate(projects):
    with cols[i]:
        st.markdown(f"""
        <div class="card">
            <div class="project-title">{proj['name']}</div>
            <p class="desc">{proj['desc']}</p>
        </div>
        """, unsafe_allow_html=True)

        with st.expander("🔍 View Details"):
            st.write(proj["desc"])
            st.info("More features coming soon... 🚀")

st.divider()


st.subheader("⭐ Rate My Projects")

col1, col2 = st.columns([3,1])

with col1:
    rating = st.slider("How would you rate my work?", 1, 10, 7)

with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    submit = st.button("Submit")

if submit:
    st.success(f"🎉 Thank you! You rated my projects: {rating}/10 ⭐")


st.markdown("""
<br>
<p style='text-align: center; color: gray;'>
💡 More exciting projects coming soon!
</p>
""", unsafe_allow_html=True)