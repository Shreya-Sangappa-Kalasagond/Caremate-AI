import streamlit as st

st.title("👵 Old Age Home Service Chatbot")

st.write("Hello! How are you feeling today?")

option = st.selectbox(
    "Choose one:",
    ["Need Help", "Feeling Lonely", "Medicine Reminder", "Meal Reminder"]
)

if option == "Need Help":
    st.success("A caretaker will assist you soon.")

elif option == "Feeling Lonely":
    st.info("You are not alone ❤️. Try talking to friends and family.")

elif option == "Medicine Reminder":
    st.warning("💊 Please take your medicines on time.")

elif option == "Meal Reminder":
    st.warning("🍲 Time for your meal.")