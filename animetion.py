import streamlit as st

st.set_page_config(page_title="Special Surprise for Sister ❤️", page_icon="🌸", layout="centered")

# CSS Styling
st.markdown("""
    <style>
    .stApp { background-color: #0f0c29; color: white; }
    h1 { color: #FFD700; text-align: center; font-family: 'Georgia', serif; }
    .stButton>button { background-color: #FF007F; color: white; font-weight: bold; border-radius: 10px; width: 100%; height: 50px; }
    </style>
""", unsafe_allow_html=True)

st.title("✨ HAPPY RAKSHA BANDHAN! ✨")

if 'submitted' not in st.session_state:
    st.session_state.submitted = False

# 1. सवाल-जवाब फॉर्म
if not st.session_state.submitted:
    with st.form("rakhi_form"):
        st.subheader("🌸 आपके लिए 3 खास सवाल 🌸")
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

# 2. मोबाइल एनीमेशन और मैसेज
else:
    st.balloons()
    
    st.markdown(f"<h2 style='text-align: center; color: #FF69B4;'>Dearest {st.session_state.name}, Miss you so much! ❤️</h2>", unsafe_allow_html=True)
    
    # HTML5 Canvas Glowing Spiral Animation
    canvas_code = """
    <div style="text-align: center;">
        <canvas id="rakhiCanvas" width="350" height="350"></canvas>
    </div>
    <script>
        const canvas = document.getElementById('rakhiCanvas');
        const ctx = canvas.getContext('2d');
        let angle = 0;
        let i = 0;

        function draw() {
            if (i < 200) {
                ctx.save();
                ctx.translate(175, 175);
                ctx.rotate(angle);
                
                let hue = (i * 5) % 360;
                ctx.strokeStyle = `hsl(${hue}, 100%, 50%)`;
                ctx.lineWidth = 2;
                
                ctx.beginPath();
                ctx.moveTo(0, 0);
                ctx.lineTo(i * 0.8, i * 0.8);
                ctx.stroke();
                
                ctx.restore();
                angle += 0.1;
                i += 0.8;
                requestAnimationFrame(draw);
            }
        }
        draw();
    </script>
    """
    st.components.v1.html(canvas_code, height=360)

    st.write("---")
    st.success(f"🎁 **आपकी विश:** {st.session_state.wish}")
    st.info(f"💭 **यादें:** {st.session_state.remember}")
    st.write("---")
    
    st.markdown("<h4 style='text-align: center; color: #00FFFF;'>दूर रहकर भी हमारा प्यार हमेशा अटूट रहेगा! 🧵✨</h4>", unsafe_allow_html=True)