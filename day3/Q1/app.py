
import streamlit as st
import pandas as pd
import duckdb

st.title("CSV SQL Query Executor")

file = st.file_uploader("Upload CSV File", type=["csv"])

if file is not None:

    df = pd.read_csv(file)

    st.subheader("CSV Data")
    st.dataframe(df)

    st.subheader("Enter SQL Query")

    query = st.text_area(
        "Write SQL Query",
        "SELECT * FROM df"
    )

    if st.button("Execute Query"):

        try:
            result = duckdb.query(query).to_df()

            st.subheader("Query Result")
            st.dataframe(result)

        except Exception as e:
            st.error(f"Error: {e}")
