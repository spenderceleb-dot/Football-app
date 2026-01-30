import streamlit as st
import random

st.set_page_config(page_title="Termux Football Manager", page_icon="⚽")

st.title("⚽ Mobile Football Manager")
st.write("Build your team and win the league!")

team = st.text_input("Enter your Team Name:", "Real Madrid")
opponent = "Man City"

if st.button("Start Match"):
    with st.spinner('Match in progress...'):
        # Simulation logic
        your_score = random.randint(0, 5)
        cpu_score = random.randint(0, 5)
        
        st.header(f"{team} {your_score} - {cpu_score} {opponent}")
        
        if your_score > cpu_score:
            st.success("Victory! You earned $500 in-game cash! 🏆")
        elif your_score < cpu_score:
            st.error("Defeat. Try a better formation next time. ❌")
        else:
            st.warning("A tough draw! 🤝")

st.sidebar.info("App created in Termux. Follow my journey to see how I build this!")

