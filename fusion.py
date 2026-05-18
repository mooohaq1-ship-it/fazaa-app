import streamlit as st
from streamlit_mic_recorder import streamlit_mic_recorder
import time

st.set_page_config(page_title="تطبيق فزعة الخارق 2026", page_icon="⚡️", layout="wide")

st.markdown("""
    <style>
    .stApp { background-color: #0F0C20; color: #FFFFFF; }
    .stButton>button { background-color: #7B2CBF; color: white; border-radius: 10px; font-size: 18px; }
    .welcome-text { font-size: 32px; font-weight: bold; color: #E0AAFF; text-align: center; }
    </style>
    """, unsafe_allow_html=True)

st.markdown('<p class="welcome-text">⚡️ يا هلا ومرحبا بك يا محمد، أبشر بالفزعة! ⚡️</p>', unsafe_allow_html=True)
st.write("---")

st.sidebar.title("🤖 غرف العمليات والعمالقة")
models_selection = st.sidebar.multiselect(
    "اختر العمالقة لتشغيلهم في نفس الوقت:",
    ["ChatGPT (GPT-5/o1)", "Gemini 3 Flash", "Claude 4", "DeepSeek-V4", "Grok 3"],
    default=["ChatGPT (GPT-5/o1)", "Gemini 3 Flash"]
)

st.sidebar.write("---")
st.sidebar.title("📁 مركز رفع الملفات الذكي")
uploaded_files = st.sidebar.file_uploader(
    "ارفع (صور، مقاطع فيديو، ملفات PDF)", 
    type=["pdf", "png", "jpg", "jpeg", "mp4"], 
    accept_multiple_files=True
)

st.subheader("🎙 مكالمة لايف وتسجيل صوتي")
col1, col2 = st.columns([1, 4])

with col1:
    st.write("اضغط للتحدث:")
    audio_record = streamlit_mic_recorder(start_prompt="🎤 ابدأ الفزعة الصوتية", stop_prompt="🛑 إيقاف وحفظ", key='mic')

with col2:
    if audio_record:
        st.audio(audio_record['bytes'], format='audio/wav')
        st.success(" جارٍ معالجة صوتك وتحويله لنص...")

st.write("---")
user_input = st.chat_input("اسأل فزعة، أو اطلب تحليل الملفات، أو سولف معه...")

if user_input:
    st.chat_message("user").write(user_input)
    with st.spinner("🤖 العمالقة يفكرون معك..."):
        time.sleep(1.5)
        st.markdown("### 🏆 الخلاصة الذكية المدمجة من العمالقة:")
        st.info("مرحباً يا محمد، قمنا بتحليل سؤالك وجاري جلب الرد الفعلي...")
        for model in models_selection:
            with st.expander(f"🔮 تحليل وإجابة {model}"):
                st.write(f"هنا تظهر إجابة {model} الدقيقة لعام 2026 فور ربط الـ API.")
