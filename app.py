import streamlit as st
import streamlit.components.v1 as components
import os

st.set_page_config(page_title="ANJFLIX", page_icon="\U0001f497", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""<style>
#MainMenu, header, footer, [data-testid="stToolbar"],
[data-testid="stDecoration"], [data-testid="stStatusWidget"] {display:none;}
[data-testid="stHeader"] {display:none;}
.block-container {padding:0 !important; max-width:100% !important;}
[data-testid="stAppViewContainer"] {background:#141414;}
iframe {border:none !important;}
</style>""", unsafe_allow_html=True)

html_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "anjflix.html")
with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

components.html(html, height=2000, scrolling=True)
