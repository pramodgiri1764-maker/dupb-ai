import streamlit as st
from PIL import Image
import io
import base64
import requests

st.set_page_config(page_title="DUPB AI", page_icon="✨", layout="centered")

st.markdown("""
<style>
    header { visibility: hidden !important; display: none !important; }
    [data-testid="stToolbar"] { display: none !important; visibility: hidden !important; }
    [data-testid="stDecoration"] { display: none !important; }
    [data-testid="stStatusWidget"] { display: none !important; }
    [data-testid="collapsedControl"] { display: none !important; }
    [data-testid="stAppDeployButton"] { display: none !important; visibility: hidden !important; }
    [data-testid="stMainMenu"] { display: none !important; visibility: hidden !important; }
    [data-testid="stHeader"] { display: none !important; }
    [data-testid="stBottom"] { padding-bottom: 0px !important; }
    footer { display: none !important; visibility: hidden !important; }
    #MainMenu { visibility: hidden !important; display: none !important; }
    .stAppDeployButton { display: none !important; visibility: hidden !important; opacity: 0 !important; pointer-events: none !important; }
    div[data-testid="stAppDeployButton"] { display: none !important; }
    button[kind="header"] { display: none !important; }
    iframe[title="streamlit"] { display: none !important; }
    .stApp { background-color: #FFFFFF !important; }
    .block-container { padding-top: 1rem !important; padding-left: 1rem !important; padding-right: 1rem !important; max-width: 700px !important; padding-bottom: 8rem !important; }
    h1 { color: #1A0A2E !important; text-align: center !important; font-size: 36px !important; font-weight: 800 !important; }
    p, label, span { color: #1A0A2E !important; font-weight: 500 !important; }
    .logo-center { display: flex !important; justify-content: center !important; align-items: center !important; width: 100% !important; text-align: center !important; }
    .logo-center img { width: 170px !important; height: auto !important; display: block !important; margin: 0 auto !important; }
    [data-testid="stFileUploader"] { background: #F8F5FF !important; border: 2px dashed #6A0DAD !important; border-radius: 18px !important; padding: 15px !important; }
    [data-testid="stFileUploader"] section { background: white !important; border: none !important; }
    [data-testid="stFileUploader"] button { background: #6A0DAD !important; color: white !important; border: none !important; border-radius: 10px !important; width: 100% !important; }
    [data-testid="stFileUploader"] button * { color: white !important; }
    [data-testid="stFileUploader"] small { color: #1A0A2E !important; }
    .answer-box { background: #FFFFFF !important; border: 2px solid #6A0DAD !important; border-radius: 15px !important; padding: 18px !important; margin: 10px 0px !important; }
    .answer-box * { color: #000000 !important; opacity: 1 !important; font-size: 16px !important; line-height: 1.7 !important; font-weight: 500 !important; }
    .answer-box p, .answer-box div, .answer-box span, .answer-box li { color: #000000 !important; opacity: 1 !important; }
    .question-box { background: #F8F5FF !important; border-radius: 12px !important; padding: 12px !important; margin: 10px 0px !important; }
    .question-box p { color: #6A0DAD !important; font-weight: 700 !important; }
    .error-box { background: #FFFFFF !important; border: 2px solid #FF0000 !important; border-radius: 15px !important; padding: 18px !important; margin: 10px 0px !important; }
    .error-box * { color: #000000 !important; }
    [data-testid="stChatInput"] { position: fixed !important; bottom: 20px !important; left: 50% !important; transform: translateX(-50%) !important; width: 90% !important; max-width: 700px !important; background: white !important; border-radius: 25px !important; border: 2px solid #6A0DAD !important; z-index: 1000 !important; }
    [data-testid="stChatInput"] textarea { color: black !important; }
    [data-testid="stChatInput"] button { background: #6A0DAD !important; color: white !important; }
    @media only screen and (max-width: 600px) {
        .block-container { padding-left: 12px !important; padding-right: 12px !important; padding-bottom: 8rem !important; }
        h1 { font-size: 28px !important; }
        .logo-center img { width: 140px !important; }
        .answer-box { padding: 14px !important; }
        .answer-box * { font-size: 15px !important; }
        [data-testid="stChatInput"] { width: 94% !important; left: 50% !important; transform: translateX(-50%) !important; bottom: 20px !important; }
    }
</style>
""", unsafe_allow_html=True)

try:
    with open("image.png", "rb") as f:
        logo_base64 = base64.b64encode(f.read()).decode()
    st.markdown(f"<div class='logo-center'><img src='data:image/png;base64,{logo_base64}'></div>", unsafe_allow_html=True)
except:
    st.markdown("<h1>✨ DUPB AI ✨</h1>", unsafe_allow_html=True)

st.markdown("<h1>DUPB AI</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; font-size:16px;'>Your Photo, But <b>More Beautiful.</b> ✨<br>Upload an image or ask any question.</p>", unsafe_allow_html=True)

try:
    API_KEY = st.secrets["GROQ_API_KEY"]
except:
    API_KEY = ""

if "chat" not in st.session_state:
    st.session_state.chat = []

st.markdown("---")
uploaded = st.file_uploader("Upload Your Photo (Optional)", type=["jpg", "jpeg", "png", "webp"])
if uploaded:
    img = Image.open(uploaded).convert("RGB")
    st.image(img, caption="Your Photo", width="stretch")

for q, a in st.session_state.chat:
    st.markdown(f"<div class='question-box'><p>YOU: {q}</p></div>", unsafe_allow_html=True)
    st.markdown(f"<div class='answer-box'><p style='color:#000000 !important; opacity:1 !important; font-size:16px !important; font-weight:500 !important;'>{a}</p></div>", unsafe_allow_html=True)

st.markdown("<br><br><br>", unsafe_allow_html=True)
question = st.chat_input("Ask Your Question...")

if question:
    if API_KEY == "":
        st.markdown("<div class='error-box'><p>❌ API Key not found!</p></div>", unsafe_allow_html=True)
    else:
        with st.spinner("DUPB AI is thinking..."):
            img_base64 = ""
            if uploaded:
                buf = io.BytesIO()
                img.save(buf, format="JPEG")
                img_base64 = base64.b64encode(buf.getvalue()).decode()
            headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
            # Agar image hai toh usko acche se padhne ko bolo
            if img_base64:
                user_text = f"Look at this image carefully. Read ALL text visible in this image. Do not say 'does not mention'. If it is a syllabus, list every topic one by one and explain each topic in simple easy English with example. Question: {question}"
            else:
                user_text = f"Question: {question}"
            content = [{"type": "text", "text": user_text}]
            if img_base64:
                content.append({"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{img_base64}"}})
            if img_base64:
                # VISION MODELS - jo photo padh sakte hai
                models_to_try = ["meta-llama/llama-4-scout-17b-16e-instruct", "qwen/qwen3-vl-32b", "meta-llama/llama-4-maverick-17b-128e-instruct"]
            else:
                models_to_try = ["openai/gpt-oss-20b", "openai/gpt-oss-120b", "qwen/qwen3-32b"]
            ans = None
            last_error = ""
            for model in models_to_try:
                try:
                    payload = {
                        "model": model,
                        "messages": [
                            {"role": "system", "content": "You are DUPB AI. You were made by Deep Shikha on 28 December. Rule: ONLY when user asks who made you, who developed you, who created you, kisne banaya, then say Made by Deep Shikha on 28 December. For all other questions, answer normally in detail. If user uploads an image, READ all text in image carefully. Never say does not mention or cannot see. If it is syllabus, explain each and every topic one by one in simple English with example. Never give only one line answer. Never say OpenAI made you."},
                            {"role": "user", "content": content}
                        ],
                        "max_tokens": 2000
                    }
                    res = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=headers, json=payload, timeout=60)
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
                st.markdown(f"<div class='error-box'><p>❌ Groq Error: {last_error}</p></div>", unsafe_allow_html=True)
