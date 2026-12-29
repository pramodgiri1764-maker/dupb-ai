import streamlit as st
from PIL import Image
import io
import base64
import requests

st.set_page_config(page_title="DUPB AI", page_icon="✨", layout="centered")

# --- PERFECT CLEAN DESIGN ---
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
    .stButton>button {
        background: linear-gradient(90deg, #6A0DAD, #FF8A00);
        color: white !important; border-radius: 30px; height: 55px; width: 100%;
        font-size: 18px; font-weight: 700; border: none;
    }
</style>
""", unsafe_allow_html=True)

# --- LOGO CENTER ---
c1, c2, c3 = st.columns([1, 1, 1])
with c2:
    try:
        st.image("image.PNG", width=180)
    except:
        st.markdown("<h1>✨ DUPB AI ✨</h1>", unsafe_allow_html=True)

st.markdown("<h1>DUPB AI</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; font-size:16px;'>Your Photo, But <b>More Beautiful.</b> ✨<br>Upload an image or ask any question. DUPB AI will analyze and answer intelligently.</p>", unsafe_allow_html=True)

try:
    API_KEY = st.secrets["GROQ_API_KEY"]
except:
    API_KEY = ""

st.markdown("---")

uploaded = st.file_uploader("Upload Your Photo (Optional)", type=["jpg", "jpeg", "png", "webp"])
question = st.text_input("Ask Your Question...")

if uploaded:
    img = Image.open(uploaded).convert("RGB")
    st.image(img, caption="Your Photo", width="stretch")

if st.button("✨ Ask DUPB AI"):
    if not question:
        st.warning("Please enter your question first!")
    elif API_KEY == "":
        st.error("API Key not found in Secrets! Please add GROQ_API_KEY in Streamlit Secrets.")
    else:
        with st.spinner("DUPB AI is thinking..."):
            try:
                img_base64 = ""
                if uploaded:
                    buf = io.BytesIO()
                    img.save(buf, format="JPEG")
                    img_base64 = base64.b64encode(buf.getvalue()).decode()

                headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
                content = [{"type": "text", "text": f"You are DUPB AI, a professional and intelligent assistant. Answer clearly in professional English. Question: {question}"}]
                if img_base64:
                    content.append({"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{img_base64}"}})

                payload = {
                    "model": "llama-3.2-11b-vision-preview",
                    "messages": [{"role": "user", "content": content}],
                    "max_tokens": 1000
                }
                res = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=headers, json=payload)
                ans = res.json()["choices"][0]["message"]["content"]
                st.success(ans)
            except Exception as e:
                st.error(f"Error: {e}")

st.markdown("---")
st.markdown("<p style='text-align:center; font-size:13px;'>Made with ❤️ by DUPB AI | Something Different, Something New</p>", unsafe_allow_html=True)
