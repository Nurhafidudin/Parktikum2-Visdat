import streamlit as st
import graphviz as graphviz

st.title("Graphviz")
st.write("Kelompok 11")
st.markdown("""
- shilma putri - 0110222168
- Taufik Hidayat - 0110222187
- Nurhafidudin - 0110222110
""")

st.graphviz_chart("""
    digraph {
    "Training Data" -> "ML Algorithm"
    "ML Algorithm" -> "Model"
    "Model" ->  "Results Forecasting"
    "New Data" -> "Model"              
    }
""")
