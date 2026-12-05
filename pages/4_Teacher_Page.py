import pandas as pd
import streamlit as st
from utils import sidebar, WH_ITEMS, ORDINAL_ITEMS, UNSCRAMBLE_ITEMS, LESSON_URL

st.set_page_config(page_title="Teacher Page", page_icon="👩‍🏫", layout="wide")
sidebar()

st.title("👩‍🏫 Teacher Page")

st.subheader("Lesson information")
st.table(pd.DataFrame({
    "Item": ["Target learners", "Lesson topic", "Duration", "Learning Focus 1", "Learning Focus 2", "Textbook"],
    "Description": ["Middle school students (Grade 1)", "Birthday customs around the world (Lesson 5)",
                    "45 minutes", "Grammar (wh-questions, ordinals)", "Writing (questions and sentences)",
                    "Lesson 5: Happy Birthday Around the World"],
}).set_index("Item"))

st.subheader("Lesson plan")
plan = pd.DataFrame([
    ["Introduction", 5, "Greets in five languages, shows the warm-up", "Guess the language, share birthday customs", "Home page"],
    ["Grammar Activity 1", 12, "Models wh-questions, monitors answers", "Choose wh-words, check answers", "Grammar Practice (tab 1)"],
    ["Grammar Activity 2", 8, "Explains ordinal rules, gives hints", "Ordinals and unscramble", "Grammar Practice (tabs 2-3)"],
    ["Writing Activity", 15, "Gives feedback, walks around", "Write 3 questions and 2-3 sentences", "Writing Practice"],
    ["Review and Assessment", 5, "Checks My Results screens", "Self-check, reflect on mistakes", "My Results"],
], columns=["Stage", "Minutes", "Teacher", "Learners", "Digital resource"])
st.dataframe(plan, hide_index=True, use_container_width=True)
st.caption(f"Total: {plan['Minutes'].sum()} minutes")

st.subheader("Answer key")
with st.expander("Show answers"):
    st.markdown("**Wh-words**")
    for i, it in enumerate(WH_ITEMS, 1):
        st.write(f"{i}. {it['q'].replace('___', it['answer'])}")
    st.markdown("**Ordinals**")
    for i, it in enumerate(ORDINAL_ITEMS, 1):
        st.write(f"{i}. {it['q'].replace('___', it['answer'])}")
    st.markdown("**Unscramble**")
    for i, it in enumerate(UNSCRAMBLE_ITEMS, 1):
        st.write(f"{i}. {it['answer']}")

st.subheader("Assessment tips")
st.markdown(
    "Learners check themselves through instant feedback and the My Results page. "
    "The teacher walks around, asks students to show their accuracy chart, and reads "
    "the writing feedback to decide which grammar point to reteach."
)
st.link_button("📖 Open Lesson 5", LESSON_URL)
