
import streamlit as st
from agent import ask_agent
from PIL import Image
import os

st.set_page_config(
    page_title="AI Data Analyst Agent",
    page_icon="📊",
    layout="wide"
)

st.title("📊 AI Data Analyst Agent")
st.write("Ask questions about your sales data.")

question = st.text_input(
    "Enter your question:"
)

if st.button("Analyze"):

    if question:

        with st.spinner("Analyzing..."):

            answer = ask_agent(question)

        st.subheader("AI Insights")

        st.write(answer)

        if os.path.exists("sales_chart.png"):

            st.subheader("Visualization")

            image = Image.open(
                "sales_chart.png"
            )

            st.image(
                image,
                use_container_width=True
            )