import re
from datetime import datetime

import streamlit as st

LESSON_URL = "https://mk316.github.io/Lessons/lessons/lesson5/Lesson5.html"

# ---------- Grammar 1: wh-questions ----------
WH_ITEMS = [
    {"q": "___ is your birthday?", "reply": "It's on July 15th.",
     "options": ["When", "Why", "Who", "What"], "answer": "When",
     "hint": "날짜를 묻는 의문사는 When이에요."},
    {"q": "___ do you eat seaweed soup?", "reply": "Because it reminds us of our moms.",
     "options": ["What", "Why", "Where", "When"], "answer": "Why",
     "hint": "대답이 Because로 시작하면 이유를 묻는 Why예요."},
    {"q": "___ do you eat on your birthday?", "reply": "I eat cake.",
     "options": ["Who", "Why", "What", "How"], "answer": "What",
     "hint": "먹는 '것'을 묻는 의문사는 What이에요."},
    {"q": "___ is at the party?", "reply": "My friends are.",
     "options": ["Who", "Where", "When", "Why"], "answer": "Who",
     "hint": "사람을 묻는 의문사는 Who예요."},
    {"q": "___ do you celebrate your birthday?", "reply": "At home.",
     "options": ["When", "Where", "Who", "Why"], "answer": "Where",
     "hint": "장소를 묻는 의문사는 Where예요."},
    {"q": "___ old are you?", "reply": "I'm thirteen.",
     "options": ["How", "What", "Who", "Why"], "answer": "How",
     "hint": "나이는 How old로 물어요."},
]

# ---------- Grammar 2: ordinals ----------
ORDINAL_ITEMS = [
    {"q": "My birthday is on May ___ (3).", "options": ["3th", "3rd", "3nd"], "answer": "3rd",
     "hint": "1st, 2nd, 3rd는 불규칙이에요."},
    {"q": "My birthday is on June ___ (12).", "options": ["12th", "12nd", "12rd"], "answer": "12th",
     "hint": "11, 12, 13은 모두 th를 써요."},
    {"q": "My birthday is on March ___ (21).", "options": ["21th", "21st", "21rd"], "answer": "21st",
     "hint": "끝자리가 1이면 st (11 제외)."},
    {"q": "My birthday is on August ___ (2).", "options": ["2nd", "2th", "2rd"], "answer": "2nd",
     "hint": "2는 second → 2nd."},
    {"q": "My birthday is on October ___ (30).", "options": ["30st", "30th", "30nd"], "answer": "30th",
     "hint": "대부분의 숫자는 th를 붙여요."},
]

# ---------- Grammar 3: unscramble ----------
UNSCRAMBLE_ITEMS = [
    {"words": ["noodles", "do", "Why", "eat", "you", "long"], "answer": "Why do you eat long noodles?"},
    {"words": ["is", "When", "birthday", "your"], "answer": "When is your birthday?"},
    {"words": ["you", "eat", "do", "seaweed", "Why", "soup"], "answer": "Why do you eat seaweed soup?"},
    {"words": ["birthday", "is", "My", "on", "May", "3rd"], "answer": "My birthday is on May 3rd."},
    {"words": ["do", "What", "on", "you", "eat", "your", "birthday"], "answer": "What do you eat on your birthday?"},
]

MONTHS = ["january", "february", "march", "april", "may", "june", "july",
          "august", "september", "october", "november", "december"]


def init_state():
    st.session_state.setdefault("nickname", "")
    st.session_state.setdefault("grammar_log", [])
    st.session_state.setdefault("writing_log", [])


def sidebar():
    init_state()
    with st.sidebar:
        st.header("🎂 Birthday Around the World")
        st.text_input("Your nickname", key="nickname", placeholder="e.g., Hajun")
        st.link_button("📖 Open Lesson 5 (textbook)", LESSON_URL)
        st.caption("Your results are saved only while this page is open.")


def who():
    return st.session_state.get("nickname") or "Guest"


def normalize(text):
    text = re.sub(r"[^\w\s']", "", text.lower())
    return " ".join(text.split())


def log_grammar(activity, question, answer, correct):
    st.session_state["grammar_log"].append({
        "time": datetime.now().strftime("%H:%M:%S"),
        "student": who(),
        "activity": activity,
        "question": question,
        "answer": answer,
        "correct": bool(correct),
    })


def grade_items(activity, prompts, user_answers, correct_answers, hints):
    """Show feedback for each item, log results, and return the score."""
    score = 0
    for i, (p, ua, ca, h) in enumerate(zip(prompts, user_answers, correct_answers, hints), 1):
        if not ua:
            st.warning(f"{i}. Not answered. Try again!")
            continue
        ok = normalize(ua) == normalize(ca)
        log_grammar(activity, p, ua, ok)
        if ok:
            score += 1
            st.success(f"{i}. ✅ Correct! → {ca}")
        else:
            msg = f"{i}. ❌ Your answer: {ua}"
            if h:
                msg += f"  \n💡 Hint: {h}"
            st.error(msg)
    return score


def check_question(text, wh):
    issues = []
    t = text.strip()
    if not t:
        return ["Please write a question."]
    if not t[0].isupper():
        issues.append("Start with a capital letter.")
    if not t.endswith("?"):
        issues.append("End with a question mark (?).")
    if t.split()[0].lower().strip(",") != wh.lower():
        issues.append(f"Start with '{wh}'.")
    if len(t.split()) < 4:
        issues.append("Make it a little longer (at least 4 words).")
    return issues


def check_birthday_text(text):
    issues = []
    t = text.strip()
    if not t:
        return ["Please write about your birthday."]
    if not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", t):
        issues.append("Use an ordinal number for the date (e.g., May 3rd).")
    if not any(m in t.lower() for m in MONTHS):
        issues.append("Include the month (e.g., July).")
    if len(re.findall(r"[.!?]", t)) < 2:
        issues.append("Write at least 2 sentences.")
    if not t[0].isupper():
        issues.append("Start with a capital letter.")
    return issues
