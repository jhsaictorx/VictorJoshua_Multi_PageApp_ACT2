import streamlit as st

st.set_page_config(page_title="Contact Me", page_icon="📞")


st.markdown("""
    <style>
        .title {
            color: #4A90E2;
            text-align: center;
        }
        .subtitle {
            text-align: center;
            color: #7f8c8d;
            margin-bottom: 20px;
        }
        .form-box {
            background-color: #ffffff;
            padding: 25px;
            border-radius: 12px;
            box-shadow: 0px 4px 10px rgba(0,0,0,0.1);
        }
        .stButton>button {
            background-color: #4A90E2;
            color: white;
            border-radius: 8px;
            height: 45px;
            width: 100%;
            font-size: 16px;
        }
        .stButton>button:hover {
            background-color: #357ABD;
        }
    </style>
""", unsafe_allow_html=True)


st.markdown('<h1 class="title">📞 Contact Me</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">I’d love to hear from you! Send me a message 💬</p>', unsafe_allow_html=True)


with st.container():
    st.markdown('<div class="form-box">', unsafe_allow_html=True)

    with st.form("contact_form"):
        name = st.text_input("👤 Your Name")
        email = st.text_input("📧 Email")
        message = st.text_area("💬 Message")

        submitted = st.form_submit_button("Send Message 🚀")

        if submitted:
            if name and email and message:
                st.success(f"✅ Thanks {name}, your message has been sent!")
            else:
                st.error("⚠️ Please fill in all fields.")

    st.markdown('</div>', unsafe_allow_html=True)


st.markdown("""
<br>
<p style='text-align: center; color: gray;'>
✨ I usually reply within 24 hours
</p>
""", unsafe_allow_html=True)