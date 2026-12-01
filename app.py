from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Um Natal Perfeito", page_icon="🎄", layout="wide", initial_sidebar_state="collapsed")

# esconde o cabeçalho do Streamlit e tira as margens para o jogo ocupar a tela
st.markdown(
    """<style>
    #MainMenu, header, footer {visibility: hidden;}
    .block-container {padding: 0.5rem 0.5rem 0 !important; max-width: 100% !important;}
    </style>""",
    unsafe_allow_html=True,
)

st.iframe(Path(__file__).parent / "jogo.html", height=1150)
