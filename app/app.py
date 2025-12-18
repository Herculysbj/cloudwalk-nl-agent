import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

from nlp import parse_question
from sql_generator import generate_sql
from charts import render_chart

st.set_page_config(page_title="CloudWalk KPI Agent", layout="wide")

st.title("CloudWalk Natural Language KPI Agent")

engine = create_engine("sqlite:///db/database.db")

question = st.text_input(
    "Ask a business question:",
    placeholder="Which product has the highest TPV?"
)

if question:
    parsed = parse_question(question)
    sql = generate_sql(parsed)

    df = pd.read_sql(sql, engine)

    st.subheader("Generated SQL")
    st.code(sql, language="sql")

    st.subheader("Results")
    st.dataframe(df)

    fig = render_chart(df, parsed)
    st.plotly_chart(fig, use_container_width=True)