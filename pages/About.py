import streamlit as st
import os

st.set_page_config(page_title="About Me", page_icon="👤")


st.markdown("""
    <style>
        .main {
            background-color: #f5f7fa;
        }
        h1 {
            color: #4A90E2;
        }
        h3 {
            color: #2C3E50;
        }
        .highlight {
            color: #E67E22;
            font-weight: bold;
        }
        .box {
            background-color: #ffffff;
            padding: 15px;
            border-radius: 10px;
            box-shadow: 0px 2px 6px rgba(0,0,0,0.1);
        }
    </style>
""", unsafe_allow_html=True)


st.title("👤 About Me")


image_path = os.path.join("assets", "Joshua.jpg")

col1, col2 = st.columns([1, 2])

with col1:
    if os.path.exists(image_path):
        st.image(image_path, width=200)
    else:
        st.warning("Profile image not found in assets folder.")

with col2:
    st.markdown("""
    <div class="box">
    Hi! I'm <span class="highlight">Joshua R Victor</span> 👋  

    I am a student passionate about learning technology and building simple but useful applications.  
    I enjoy exploring new tools and improving my skills step by step.  

    <br>
    <em>"Small projects can create real impact."</em>
    </div>
    """, unsafe_allow_html=True)

st.divider()


st.markdown("### 🌱 My Journey")

st.markdown("""
<div class="box">
I started learning programming because I was curious about how apps and websites work.  
Now, I build projects using <span class="highlight">Python</span> and <span class="highlight">Streamlit</span>.  

Each project helps me improve my skills and turn ideas into real applications.
</div>
""", unsafe_allow_html=True)

st.divider()


st.subheader("💬 Get to Know Me")

interest = st.selectbox(
    "What would you like to know about me?",
    ["My Hobbies", "Why I Chose CS", "My Goals"]
)

if interest == "My Hobbies":
    st.markdown("""
    <div class="box">
    🎧 Listening to music <br>
    📚 Reading tech blogs <br>
    ☕  Coffee while coding <br>
    ⚽ Playing football <br>
    📷 Photography & editing <br>
    ✍️ Writing ideas
    </div>
    """, unsafe_allow_html=True)

elif interest == "Why I Chose CS":
    st.markdown("""
    <div class="box">
    I chose Computer Science because I enjoy solving problems and building useful systems.  
    Technology allows me to create tools that make life easier.
    </div>
    """, unsafe_allow_html=True)

else:
    st.markdown("""
    <div class="box">
    🚀 Become a skilled developer <br>
    📚 Learn new technologies <br>
    🌍 Build impactful apps <br>
    🤝 Work with teams <br>
    💡 Turn ideas into reality
    </div>
    """, unsafe_allow_html=True)

st.divider()


st.subheader("🎉 Fun Interaction")

name = st.text_input("Enter your name:")

if name:
    st.markdown(f"""
    <div class="box">
    💖 Nice to meet you, <span class="highlight">{name}</span>!  
    Thanks for visiting my page!
    </div>
    """, unsafe_allow_html=True)
