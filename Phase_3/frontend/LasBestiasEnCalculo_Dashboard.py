import streamlit as st

# On first load, go to register page
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# Redirect
if st.session_state.logged_in:
    st.switch_page("pages/Home.py")
else:
    st.switch_page("pages/Login.py")
