import streamlit as st
import pandas as pd
import numpy as np

st.title("Bar Chart")
st.write("Kelompok 11")
st.markdown("""
- shilma putri (0110222168)
- Taufik Hidayat (0110222187)
- Nurhafidudin (0110222110)
""")
df = pd.DataFrame(
    np.random.randn(50, 2)/[10,10] + [15.4589, 75.0078],
    columns=["latitude", "longitude"]
)

st.map(df)