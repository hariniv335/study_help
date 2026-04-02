import streamlit as st
import random

st.set_page_config(page_title="Smart Study AI", page_icon="🧠")

st.title("🧠 Smart Study AI Helper")
st.write("👉 Topic select pannunga 😎")

# Data
data = {
    "Python": {
        "notes": "Python oru powerful programming language.",
        "points": ["Easy to learn", "AI & Data Science la use", "Popular language"],
        "quiz": ["Python na enna?", "Indentation na enna?"]
    },
    "AI": {
        "notes": "AI na machines human mathiri think pannradhu.",
        "points": ["Automation", "Machine Learning", "Deep Learning"],
        "quiz": ["AI na enna?", "Example sollu"]
    },
    "Java": {
        "notes": "Java oru object oriented programming language.",
        "points": ["Platform independent", "Secure", "Widely used"],
        "quiz": ["Java enna?", "OOP na enna?"]
    },
    "DBMS": {
        "notes": "DBMS data manage panna use aagum.",
        "points": ["Stores data", "Security", "Easy access"],
        "quiz": ["DBMS na enna?", "SQL use enna?"]
    },
    "C": {
        "notes": "C oru basic programming language.",
        "points": ["Fast", "Low-level control", "Foundation language"],
        "quiz": ["C language enna?", "Pointer na enna?"]
    }
}

# Dropdown
topic = st.selectbox("📌 Choose Topic:", list(data.keys()))

# Button
if st.button("🔍 Show Details"):
    st.success("✅ Topic Loaded!")

    st.subheader("📖 Notes")
    st.write(data[topic]["notes"])

    st.subheader("⭐ Key Points")
    for p in data[topic]["points"]:
        st.write("✔", p)

    st.subheader("❓ Quiz")
    for q in data[topic]["quiz"]:
        st.write("👉", q)

    # Random Tip
    tips = [
        "📌 Study daily",
        "📌 Practice coding",
        "📌 Revise weekly",
        "📌 Focus on basics"
    ]

    st.subheader("💡 Smart Tip")
    st.info(random.choice(tips))