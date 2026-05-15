import streamlit as st
import google.generativeai as genai

# إعداد الشاشة والواجهة الكشخة
st.set_page_config(page_title="فزعة الأسطوري", page_icon="⚡", layout="centered")

st.markdown("<h2 style='text-align: center; color: #1E88E5;'>--- فزعة الأسطوري جاهز ومستعد ---</h2>", unsafe_allow_html=True)

# خانة السؤال
user_query = st.text_input("وش في خاطرك؟ :", placeholder="اكتب سؤالك هنا بالكامل...")

if st.button("إرسال السؤال لفزعة", type="primary"):
    if user_query:
        with st.spinner("جاري الفزعة الحين..."):
            try:
                # تشغيل ذكاء جيميناي الخارق مباشرة
                model = genai.GenerativeModel("gemini-2.5-flash")
                response = model.generate_content(user_query)
                
                st.markdown("### ⚡ رد فزعة:")
                st.success(response.text)
            except Exception as e:
                st.error(f"حصل خلاف بسيط: {e}")
    else:
        st.warning("أبشر بسعدك بس اكتب لي سؤالك أول!")
