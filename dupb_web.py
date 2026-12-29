import streamlit as st
from PIL import Image
import io
import base64
import requests

st.set_page_config(page_title="DUPB AI", page_icon="✨", layout="centered")

st.markdown("""
<style>
    header { visibility: hidden !important; display: none !important; }
    [data-testid="stToolbar"] { display: none !important; }
    [data-testid="stDecoration"] { display: none !important; }
    [data-testid="stStatusWidget"] { display: none !important; }
    [data-testid="collapsedControl"] { display: none !important; }
    .stApp { background-color: #FFFFFF !important; }
    h1 { color: #1A0A2E !important; text-align: center; font-size: 36px !important; font-weight: 800 !important; }
    p, label, span { color: #1A0A2E !important; font-weight: 500 !important; }
    [data-testid="stFileUploader"] { background: #F8F5FF !important; border: 2px dashed #6A0DAD !important; border-radius: 18px !important; padding: 15px !important; }
    [data-testid="stFileUploader"] section { background: white !important; border: none !important; }
    [data-testid="stFileUploader"] button { background: #6A0DAD !important; color: white !important; border: none !important; border-radius: 10px !important; }
    .stTextInput input { color: black !important; background: white !important; border: 2px solid #6A0DAD !important; border-radius: 12px !important; }
    .stButton>button { background: linear-gradient(90deg, #6A0DAD, #FF8A00); color: white !important; border-radius: 30px; height: 55px; width: 100%; font-size: 18px; font-weight: 700; border: none; }
    .answer-box { background: #FFFFFF !important; border: 2px solid #6A0DAD !important; border-radius: 15px !important; padding: 18px !important; margin: 10px 0px !important; }
    .answer-box p, .answer-box div, .answer-box span { color: #1A0A2E !important; font-size: 16px !important; line-height: 1.6 !important; }
    .question-box { background: #F8F5FF !important; border-radius: 12px !important; padding: 12px !important; margin: 10px 0px !important; }
    .question-box p { color: #6A0DAD !important; font-weight: 700 !important; }
</style>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns([1, 1, 1])
with c2:
    try:
        st.image("image.png", width=180)
    except:
        st.markdown("<h1>✨ DUPB AI ✨</h1>", unsafe_allow_html=True)

st.markdown("<h1>DUPB AI</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; font-size:16px;'>Your Photo, But <b>More Beautiful.</b> ✨<br>Upload an image or ask any question. DUPB AI will analyze and answer intelligently.</p>", unsafe_allow_html=True)

try:
    API_KEY = st.secrets["GROQ_API_KEY"]
except:
    API_KEY = ""

if "chat" not in st.session_state:
    st.session_state.chat = []

st.markdown("---")
uploaded = st.file_uploader("Upload Your Photo (Optional)", type=["jpg", "jpeg", "png", "webp"])
question = st.text_input("Ask Your Question...", key="q_input")

if uploaded:
    img = Image.open(uploaded).convert("RGB")
    st.image(img, caption="Your Photo", width="stretch")

if st.button("✨ Ask DUPB AI"):
    if not question:
        st.warning("Please enter your question first!")
    elif API_KEY == "":
        st.error("API Key not found in Secrets!")
    else:
        with st.spinner("DUPB AI is thinking..."):
            img_base64 = ""
            if uploaded:
                buf = io.BytesIO()
                img.save(buf, format="JPEG")
                img_base64 = base64.b64encode(buf.getvalue()).decode()
            headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
            content = [{"type": "text", "text": f"You are DUPB AI, a professional assistant. Answer clearly in professional English. Question: {question}"}]
            if img_base64:
                content.append({"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{img_base64}"}})
            models_to_try = ["meta-llama/llama-4-maverick-17b-128e-instruct", "llama-3.3-70b-versatile", "llama-3.1-8b-instant"]
            if not img_base64:
                models_to_try = ["llama-3.3-70b-versatile", "llama-3.1-8b-instant", "meta-llama/llama-4-maverick-17b-128e-instruct"]
            ans = None
            last_error = ""
            for model in models_to_try:
                try:
                    payload = {"model": model, "messages": [{"role": "user", "content": content}], "max_tokens": 1000}
                    res = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=headers, json=payload, timeout=30)
                    data = res.json()
                    if "choices" in data:
                        ans = data["choices"][0]["message"]["content"]
                        break
                    else:
                        last_error = str(data)
                except Exception as e:
                    last_error = str(e)
                    continue
            if ans:
                st.session_state.chat.append((question, ans))
                st.rerun()
            else:
                st.error(f"Groq Error: {last_error}")

for q, a in st.session_state.chat:
    st.markdown(f"<div class='question-box'><p>YOU: {q}</p></div>", unsafe_allow_html=True)
    st.markdown(f"<div class='answer-box'><p>{a}</p></div>", unsafe_allow_html=True)

st.markdown("---")
st.markdown("<p style='text-align:center; font-size:13px;'>Made with ❤️ by DUPB AI | Something Different, Something New</p>", unsafe_allow_html=True)
