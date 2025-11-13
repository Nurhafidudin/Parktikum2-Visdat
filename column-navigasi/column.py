import streamlit as st
import pandas as pd
import numpy as np

st.title("Area Chart")
st.write("Kelompok 11")
st.markdown("""
- shilma putri (0110222168)
- Taufik Hidayat (0110222187)
- Nurhafidudin (0110222112)
""")

col1, col2 = st.columns(2)

col1.write("Inin adalah Kolom Pertama")
col1.image("assets/image")

col2.write("Ini adalah Kolom Kedua")