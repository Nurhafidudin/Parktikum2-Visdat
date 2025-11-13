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

df = pd.DataFrame(
    np.random.randn(40,4),
    columns=["C1", "C2", "C3", "C4"]
)

st.area_chart(df)