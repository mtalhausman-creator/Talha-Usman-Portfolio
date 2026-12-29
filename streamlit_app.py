"""Run the self-contained portfolio without external hosting or API keys."""
from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Talha Usman | Machine Learning Portfolio",
                   layout="wide", initial_sidebar_state="collapsed")

# A viewport-height frame keeps the site's sticky navigation and dialogs usable.
st.markdown("""
<style>
[data-testid="stMainBlockContainer"] {padding: 3.75rem 0 0; max-width: none;}
[data-testid="stMain"] iframe {display:block; width:100%; height:calc(100vh - 5rem); height:calc(100dvh - 5rem); border:0;}
</style>
""", unsafe_allow_html=True)

from zipfile import ZipFile

with ZipFile(Path(__file__).with_name("Talha_Streamlit.zip")) as archive:
    page = archive.read("index.html").decode("utf-8")

if hasattr(st, "iframe"):
    st.iframe(page, height=800)
else:
    from streamlit.components.v1 import html
    html(page, height=800, scrolling=True)
