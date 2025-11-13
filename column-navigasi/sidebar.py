import streamlit as st
import pandas as pd
import numpy as np

st.title("Sidebars")
st.write("Kelompok 11")
st.markdown("""
- **Shilma Puspita** - **0110122038**
- **Taufik Hidayat** - **0110222093**
- **Nurhafidudin** - **0110222110**
""")
# Sidebar
st.sidebar.title("Sidebar")
st.sidebar.radio("Are you a New User", ["Yes", "No"])
st.sidebar.slider("Select a Number", 0, 10)
