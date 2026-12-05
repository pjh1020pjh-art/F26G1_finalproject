import pandas as pd
import streamlit as st
from utils import sidebar, who

st.set_page_config(page_title="My Results", page_icon="📊", layout="wide")
sidebar()

st.title("📊 My Results")
st.write(f"Student: **{who()}**")

g = st.session_state["grammar_log"]
w = st.session_state["writing_log"]

st.subheader("Grammar")
if g:
    df = pd.DataFrame(g)
    summary = df.groupby("activity")["correct"].agg(["sum", "count"])
    summary["accuracy (%)"] = (summary["sum"] / summary["count"] * 100).round(0)
    summary = summary.rename(columns={"sum": "correct", "count": "tried"})
    st.dataframe(summary, use_container_width=True)
    st.bar_chart(summary["accuracy (%)"])
    with st.expander("See all answers"):
        st.dataframe(df, use_container_width=True)
    st.download_button("⬇️ Download grammar log (CSV)", df.to_csv(index=False).encode("utf-8-sig"),
                       file_name="grammar_results.csv", mime="text/csv")
else:
    st.info("No grammar answers yet. Try the Grammar Practice page!")

st.subheader("Writing")
if w:
    wdf = pd.DataFrame(w)
    st.dataframe(wdf, use_container_width=True)
    st.download_button("⬇️ Download writing log (CSV)", wdf.to_csv(index=False).encode("utf-8-sig"),
                       file_name="writing_results.csv", mime="text/csv")
else:
    st.info("No writing yet. Try the Writing Practice page!")
