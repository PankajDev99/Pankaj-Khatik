import streamlit as st
import time

# पेज कॉन्फ़िगरेशन
st.set_page_config(page_title="Special Surprise for Sister ❤️", page_icon="🌸", layout="centered")

st.markdown("""
    <style>
    .stApp { background-color: #0f0c29; color: white; }
    h1 { color: #FFD700; text-align: center; }
    h3 { color: #FF69B4; text-align: center; }
    </style>
""", unsafe_allow_html=True)

st.title("✨ HAPPY RAKSHA BANDHAN! ✨")

# 1. सवाल-जवाब फॉर्म
if 'submitted' not in st.session_state:
    st.session_state.submitted = False

if not st.session_state.submitted:
    with st.form("rakhi_form"):
        st.subheader("🌸 आपके लिए 3 छोटे सवाल 🌸")
        name = st.text_input("1. दुनिया की सबसे बेस्ट सिस्टर का नाम क्या है? ❤️")
        remember = st.text_input("2. क्या आपको अपने भाई की याद आती है?")
        wish = st.text_input("3. इस रक्षाबंधन पर आपकी क्या विश है? 🎁")
        
        btn = st.form_submit_button("सरप्राइज अनलॉक करें ✨")
        
        if btn:
            if name and remember and wish:
                st.session_state.name = name
                st.session_state.remember = remember
                st.session_state.wish = wish
                st.session_state.submitted = True
                st.rerun()
            else:
                st.warning("कृपया तीनों सवालों के जवाब लिखें! 🌸")

# 2. सरप्राइज मैसेज और एनीमेशन
else:
    st.balloons()  # रंग-बिरंगे गुब्बारे/आतिशबाजी एनीमेशन
    
    st.markdown(f"### Dearest {st.session_state.name}, Miss you so much! ❤️")
    
    st.write("---")
    st.success(f"🎁 **आपकी विश:** {st.session_state.wish}")
    st.info(f"💭 **यादें:** {st.session_state.remember}")
    st.write("---")
    
    st.markdown("<h4 style='text-align: center; color: #00FFFF;'>दूर रहकर भी हमारा प्यार हमेशा अटूट रहेगा! 🧵✨</h4>", unsafe_allow_html=True)