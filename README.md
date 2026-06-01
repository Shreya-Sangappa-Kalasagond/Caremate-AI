# Caremate-AI
# oldage_home_ai_app.py
# Run using: streamlit run oldage_home_ai_app.py

import streamlit as st
from datetime import datetime

st.set_page_config(page_title="Old Age Home AI Assistant", page_icon="👴", layout="wide")

# -----------------------------
# Simple AI Reply Function
# -----------------------------
def chatbot_reply(user_input):
    text = user_input.lower()

    if "medicine" in text or "tablet" in text:
        return "💊 Please take your medicines on time and drink enough water."

    elif "fever" in text:
        return "🤒 Please check body temperature and consult a doctor if fever continues."

    elif "bp" in text or "blood pressure" in text:
        return "🩺 Regular BP monitoring is important. Avoid too much salt."

    elif "sugar" in text or "diabetes" in text:
        return "🍎 Maintain a healthy diet and check sugar levels regularly."

    elif "hello" in text or "hi" in text:
        return "👋 Hello! I am your Old Age Home AI Assistant. How can I help you today?"

    elif "help" in text:
        return "✅ I can help with medicine reminders, health tips, emergency contacts, and emotional support."

    else:
        return "😊 Stay healthy and happy. Please contact caretaker if problem continues."


# -----------------------------
# Header
# -----------------------------
st.title("👴 Old Age Home Service AI App")
st.subheader("Simple AI Assistant for Senior Citizens")

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("📌 Features")
page = st.sidebar.radio(
    "Select Option",
    [
        "Home",
        "Medicine Reminder",
        "Health Problems",
        "AI Chatbot",
        "Emergency Contact"
    ]
)

# -----------------------------
# Home Page
# -----------------------------
if page == "Home":
    st.image("https://cdn-icons-png.flaticon.com/512/3048/3048122.png", width=180)

    st.markdown("""
    ### Welcome to Old Age Home Service App ❤️

    This AI-based app helps senior citizens with:
    
    - 💊 Medicine reminders
    - 🩺 Health problem guidance
    - 🤖 AI chatbot support
    - 📞 Emergency contacts
    - 😊 Daily wellness support
    """)

    st.success("Helping elderly people live safer and happier lives.")

# -----------------------------
# Medicine Reminder
# -----------------------------
elif page == "Medicine Reminder":
    st.header("💊 Medicine Reminder")

    medicine_name = st.text_input("Enter Medicine Name")
    medicine_time = st.time_input("Select Time")

    if st.button("Set Reminder"):
        st.success(
            f"Reminder Set Successfully!\n\nTake '{medicine_name}' at {medicine_time}"
        )

# -----------------------------
# Health Problems
# -----------------------------
elif page == "Health Problems":
    st.header("🩺 Health Problem Checker")

    problem = st.selectbox(
        "Select Health Problem",
        [
            "Fever",
            "Blood Pressure",
            "Diabetes",
            "Body Pain",
            "Cold & Cough"
        ]
    )

    if st.button("Get Suggestion"):

        if problem == "Fever":
            st.warning("Drink water, take rest, and consult doctor if fever increases.")

        elif problem == "Blood Pressure":
            st.info("Avoid stress and reduce salt intake.")

        elif problem == "Diabetes":
            st.info("Maintain sugar-free diet and regular exercise.")

        elif problem == "Body Pain":
            st.info("Take proper rest and light stretching.")

        elif problem == "Cold & Cough":
            st.info("Drink warm water and avoid cold food.")

# -----------------------------
# AI Chatbot
# -----------------------------
elif page == "AI Chatbot":
    st.header("🤖 AI Health Chatbot")

    user_message = st.text_input("Ask something...")

    if st.button("Send"):
        if user_message:
            response = chatbot_reply(user_message)

            st.markdown("### 👤 You")
            st.write(user_message)

            st.markdown("### 🤖 AI Assistant")
            st.success(response)

# -----------------------------
# Emergency Contact
# -----------------------------
elif page == "Emergency Contact":
    st.header("📞 Emergency Contact")

    st.write("👨 Caretaker: +91 9876543210")
    st.write("🚑 Ambulance: 108")
    st.write("🏥 Nearby Hospital: City Care Hospital")

    if st.button("Emergency Alert"):
        st.error("🚨 Emergency Alert Sent to Caretaker!")

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.caption(f"Old Age Home AI Service App | {datetime.now().year}")
