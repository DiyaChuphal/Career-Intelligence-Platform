import streamlit as st

st.set_page_config(
    page_title="Career Intelligence Platform",
    page_icon=":compass:",
    layout="wide"
)

home_page = st.Page("views/home.py", title="Home", default=True)
insights_page = st.Page("pages/1_Career_Insights.py", title="Career Insights")

pg = st.navigation([home_page, insights_page])
pg.run()