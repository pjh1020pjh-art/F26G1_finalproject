import streamlit as st
from utils import (sidebar, WH_ITEMS, ORDINAL_ITEMS, UNSCRAMBLE_ITEMS, grade_items)

st.set_page_config(page_title="Grammar Practice", page_icon="✏️", layout="wide")
sidebar()

st.title("✏️ Grammar Practice")
st.caption("Focus 1 · Wh-questions and ordinal numbers")

tab1, tab2, tab3 = st.tabs(["1. Choose the wh-word", "2. Ordinal numbers", "3. Unscramble"])

with tab1:
    st.markdown("Read the answer and choose the best question word.")
    with st.form("wh_form"):
        answers = []
        for i, it in enumerate(WH_ITEMS):
            st.markdown(f"**{i+1}.** {it['q']}  \n↳ *{it['reply']}*")
            answers.append(st.radio("choice", it["options"], index=None, horizontal=True,
                                    key=f"wh_{i}", label_visibility="collapsed"))
        sub = st.form_submit_button("Check answers")
    if sub:
        score = grade_items("Wh-words", [x["q"] for x in WH_ITEMS], answers,
                            [x["answer"] for x in WH_ITEMS], [x["hint"] for x in WH_ITEMS])
        st.metric("Score", f"{score} / {len(WH_ITEMS)}")
        if score == len(WH_ITEMS):
            st.balloons()

with tab2:
    st.markdown("Choose the correct ordinal number for each date.")
    with st.form("ord_form"):
        answers = []
        for i, it in enumerate(ORDINAL_ITEMS):
            st.markdown(f"**{i+1}.** {it['q']}")
            answers.append(st.radio("choice", it["options"], index=None, horizontal=True,
                                    key=f"ord_{i}", label_visibility="collapsed"))
        sub = st.form_submit_button("Check answers")
    if sub:
        score = grade_items("Ordinals", [x["q"] for x in ORDINAL_ITEMS], answers,
                            [x["answer"] for x in ORDINAL_ITEMS], [x["hint"] for x in ORDINAL_ITEMS])
        st.metric("Score", f"{score} / {len(ORDINAL_ITEMS)}")

with tab3:
    st.markdown("Put the words in the correct order. Type the full sentence.")
    with st.form("scr_form"):
        answers = []
        for i, it in enumerate(UNSCRAMBLE_ITEMS):
            st.markdown(f"**{i+1}.** `{'  /  '.join(it['words'])}`")
            answers.append(st.text_input("Your sentence", key=f"scr_{i}",
                                         label_visibility="collapsed",
                                         placeholder="Type the sentence here"))
        sub = st.form_submit_button("Check answers")
    if sub:
        score = grade_items("Unscramble", [" / ".join(x["words"]) for x in UNSCRAMBLE_ITEMS],
                            answers, [x["answer"] for x in UNSCRAMBLE_ITEMS],
                            ["Start with a capital letter and check the word order."] * len(UNSCRAMBLE_ITEMS))
        st.metric("Score", f"{score} / {len(UNSCRAMBLE_ITEMS)}")
