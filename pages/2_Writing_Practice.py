from datetime import datetime

import streamlit as st
from utils import sidebar, who, check_question, check_birthday_text

st.set_page_config(page_title="Writing Practice", page_icon="📝", layout="wide")
sidebar()

st.title("📝 Writing Practice")
st.caption("Focus 2 · Write questions and sentences about birthdays")

st.markdown(
    "Your friend from another country is coming to your birthday party. "
    "**Part A:** Write three questions to ask your friend about birthday customs. "
    "**Part B:** Write 2–3 sentences about your own birthday."
)

with st.form("writing_form"):
    st.subheader("Part A. Interview questions")
    q1 = st.text_input("1. Ask about the date. Start with **When**.", placeholder="When is your birthday?")
    q2 = st.text_input("2. Ask about a reason. Start with **Why**.", placeholder="Why do you eat long noodles?")
    q3 = st.text_input("3. Ask about food. Start with **What**.", placeholder="What do you eat on your birthday?")
    st.subheader("Part B. My birthday")
    body = st.text_area("Write 2–3 sentences. Use the month and an ordinal number.",
                        placeholder="My birthday is on May 3rd. I eat cake with my family.")
    sub = st.form_submit_button("Check my writing")

if sub:
    total_issues = 0
    for label, text, wh in [("Question 1", q1, "When"), ("Question 2", q2, "Why"), ("Question 3", q3, "What")]:
        issues = check_question(text, wh)
        total_issues += len(issues)
        if issues:
            st.error(f"{label}: " + " / ".join(issues))
        else:
            st.success(f"{label}: Great question! ✅")
    issues = check_birthday_text(body)
    total_issues += len(issues)
    if issues:
        st.error("Part B: " + " / ".join(issues))
    else:
        st.success("Part B: Nice writing! ✅")

    st.session_state["writing_log"].append({
        "time": datetime.now().strftime("%H:%M:%S"),
        "student": who(),
        "q1": q1, "q2": q2, "q3": q3, "my_birthday": body,
        "issues": total_issues,
    })
    if total_issues == 0:
        st.balloons()
    else:
        st.info("Fix the points above and press the button again. You can revise as many times as you like.")

st.divider()
st.subheader("✅ Self-check")
st.checkbox("My questions start with a wh-word.")
st.checkbox("My questions end with a question mark.")
st.checkbox("I used an ordinal number for my birthday (e.g., 3rd).")
st.checkbox("I started each sentence with a capital letter.")
