import streamlit as st
from services.presistance.exercise_repository import get_or_create_user

def render_login_wall():

    if st.session_state.get("user_id") is not None:
        return True

    st.title("🏋️TrainX - Real Time AI Gym Coach")
    st.markdown("### Welcome! Login to start workout")

    with st.form("Login Form", clear_on_submit=False):
        username=st.text_input("Enter a username",placeholder="Enter a unique username")
        submit_button=st.form_submit_button("Start Session",width="stretch")
        

    if submit_button:
        if not username:
            st.error("Please Enter a username !")
            return False
        user=get_or_create_user(username)
        st.session_state["username"]=user["username"]
        st.session_state["user_id"]=user["id"]
        st.rerun()