import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(page_title="Keep 'em Rolling: Innovation Led to Victory",
                   page_icon="🚚", layout="wide",
                   initial_sidebar_state="collapsed")

# Hide Streamlit's own header/footer so only the project shows
st.markdown("""
<style>
#MainMenu, header, footer {visibility: hidden;}
.block-container {padding: 0 !important; max-width: 100% !important;}
</style>
""", unsafe_allow_html=True)

html = (Path(__file__).parent / "red-ball-express.html").read_text(encoding="utf-8")
components.html(html, height=1400, scrolling=True)
