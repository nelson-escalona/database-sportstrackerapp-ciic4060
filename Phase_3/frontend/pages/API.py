import streamlit as st
import streamlit.components.v1 as components

st.title("📘 API Documentation")

swagger_url = "https://db-term-project-838448ac7a11.herokuapp.com/apidocs"

components.iframe(swagger_url, height=800, scrolling=True)