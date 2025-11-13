import streamlit as st
import pandas as pd
import numpy as np

st.title("Columns")
st.write("Kelompok 11")
st.markdown("""
- shilma Puspita - 0110122038
- Taufik Hidayat - 0110222093
- Nurhafidudin - 0110222110
""")
# Defining Columns
col1, col2 = st.columns(2)

# Inserting Elements in column 1
col1.write("First Column")
col1.image("C:\Gambar/1.png")

# Inserting Elements in column 2
col2.write("Second Column")
col2.image("C:\Gambar/2.png")
