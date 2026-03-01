import streamlit as st
import streamlit.components.v1 as components

# --- پیج سیٹنگز ---
st.set_page_config(page_title="AR Editor Pro", layout="wide")

# --- سیشن اسٹیٹ ---
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'page' not in st.session_state:
    st.session_state.page = "main"

# --- کسٹم CSS ---
st.markdown("""
    <style>
    header, [data-testid="stHeader"] { visibility: hidden; height: 0px; }
    .stApp { background-color: #0e1117; color: white; }

    /* ہیکر اسٹائل بٹنز */
    div.stButton > button {
        background-image: url('https://png.pngtree.com/thumb_back/fh260/background/20240523/pngtree-a-hackers-use-computer-image_15824759.jpg') !important;
        background-size: cover !important;
        background-position: center !important;
        color: white !important;
        border: 1px solid #1877F2 !important;
        font-weight: bold !important;
        border-radius: 8px !important;
        height: 55px !important;
        text-shadow: 2px 2px 4px #000000;
        width: 100%;
    }

    /* لوگو ڈیزائن (بائیں طرف پوزیشن) */
    .ar-logo-big {
        width: 150px; height: 150px; 
        background-color: #1877F2;
        border-radius: 50%; 
        display: flex; 
        align-items: center; 
        justify-content: center;
        color: white; 
        font-size: 70px; 
        font-weight: bold; 
        margin-bottom: 10px;
        box-shadow: 0px 0px 20px #1877F2;
        border: 4px solid white;
    }

    .social-link-btn {
        display: block; width: 100%; text-align: center; padding: 12px;
        margin-bottom: 12px; border-radius: 8px; font-weight: bold;
        text-decoration: none; color: white !important; font-size: 14px;
        background: black; border: 1px solid #333;
    }
    </style>
    """, unsafe_allow_html=True)

# --- لنک اوپن کرنے کا فنکشن ---
def open_url(url):
    components.html(f"<script>window.open('{url}', '_blank');</script>", height=0)

def show_social_links():
    st.markdown('<a href="https://www.tiktok.com/@arsadboy07" target="_blank" class="social-link-btn">🎬 TikTok ID 1</a>', unsafe_allow_html=True)
    st.markdown('<a href="https://wa.me/923264661252" target="_blank" class="social-link-btn" style="background:#25D366;">💬 Contact Number</a>', unsafe_allow_html=True)

# --- مین ایپلی کیشن لاجک ---

if not st.session_state.logged_in:
    # --- لاگ ان پیج ---
    col1, col2 = st.columns([1.2, 1])
    with col1:
        st.markdown('<div style="padding-top:100px; padding-left:0%; text-align:left;">', unsafe_allow_html=True)
        st.markdown('<div class="ar-logo-big">AR</div>', unsafe_allow_html=True)
        st.markdown('<h1 style="color:#1877F2; font-size:75px; margin:0; font-family: sans-serif; text-align:left;">AR Editor</h1>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div style="margin-top:60px; max-width:400px; margin:auto;">', unsafe_allow_html=True)
        show_social_links()
        st.markdown('<h2 style="color: #1877F2; text-align: center;">Login AR Editor</h2>', unsafe_allow_html=True)
        u_name = st.text_input("Name", key="u_log", placeholder="Username", label_visibility="collapsed")
        u_pass = st.text_input("Pass", type="password", key="p_log", placeholder="Password", label_visibility="collapsed")
        if st.button("LOG IN", use_container_width=True):
            if u_name == "Hunter boy" and u_pass == "Mehar786":
                st.session_state.logged_in = True
                st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

else:
    # --- مین ڈیش بورڈ ---
    st.markdown('<div style="display:flex; align-items:center;"><div style="width:50px; height:50px; background:#1877F2; border-radius:50%; text-align:center; line-height:50px; font-weight:bold; border:2px solid white;">AR</div><h2 style="margin-left:15px;">AR Panel</h2></div>', unsafe_allow_html=True)
    st.write("---")
    
    # --- یہاں "Select Panel" کر دیا گیا ہے ---
    st.markdown("### 🎯 Select Panel")
    
    # ہیڈ شاٹ ختم کر کے اب صرف 2 کالمز رکھے ہیں
    b1, b2 = st.columns(2)
    
    if b1.button("📍 Location"):
        st.session_state.page = "location_info"
        st.rerun()
        
    if b2.button("🕺 Emode"):
        open_url("https://tcp.mahmud-tech.online/")

    st.write("---")
    st.markdown("### 📞 Support & Links")
    show_social_links()

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.page = "main"
        st.rerun()