import streamlit as st
import tempfile
from llm import generate_sql
from db import get_schema_snippet,validate_sql
from executor import run_and_export_csv
from config import ALLOWED_TABLES
from rag import load_chroma_index,build_chroma_index
import pandas as pd
import os

st.set_page_config(page_title="Text 2 SQL", layout="wide")
st.title("Text 2 SQL")

st.markdown("Talk to DB, Create a report and export to csv")

question = st.text_area("Question", height = 100)
use_rag = st.checkbox("Use RAG Context (CHROMA index)",value=False)
if use_rag:
    st.caption("Chroma index must be built and available at CHROMA_PERSIST_DIR.")

if st.button("Run"):
    if not question.strip():
        st.warning("Please Enter a Question")

    else:
        with st.spinner("Preparing schema and (optional) RAG context..."):
            schema = get_schema_snippet()
            print("schema",schema)
            rag_context = ""
            if use_rag:
                try:
                    chroma = load_chroma_index()
                    docs = chroma.similarity_search(question,k=3)
                    rag_context = "\\n".join([d.page_content for d in docs])
                except Exception:
                    st.warning("Chroma index not available or failed to load. Use build option or check CHROMA_PERSIST_DIR.")
                    rag_context = ""
            sql = generate_sql(schema = schema, user_input=question,rag_context=rag_context)   

        st.subheader("Generated SQL (or failure token)")
        st.code(sql, language="sql")

        allowed_tables = ALLOWED_TABLES
        for i in allowed_tables:
            print("tables check",i)
        print("allowed tables in app.py",type(allowed_tables))
        if not validate_sql(sql, allowed_tables=allowed_tables):
            st.error("SQL failed validation: must be a single SELECT, safe, and reference only allowed tables/columns (or be NOT_ABLE_TO_CREATE_SQL).")
        else:
            try:
                with st.spinner("Executing/exporting"):
                    tmp = tempfile.NamedTemporaryFile(suffix=".csv",delete=False)
                    out_path, rowcount = run_and_export_csv(sql,tmp.name, allowed_tables=allowed_tables)
                if sql == "NOT_ABLE_TO_CREATE_SQL":
                    st.warning("Model could not create a SQL query for this question. A small CSV with status was generated.")
                else:
                    st.success(f"Query executed — {rowcount} rows")
                    df = pd.read_csv(out_path)
                    st.dataframe(df.head(25))

                with open(out_path, "rb") as f:
                    st.download_button("⬇️ Download results (CSV)", f, file_name="results.csv", mime="text/csv")

            except Exception as e:
                st.error(f"Execution error: {e}")

