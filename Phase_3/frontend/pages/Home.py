import streamlit as st
import requests
import pandas as pd
import altair as alt

from chatbot.chatbot import OllamaChatBot
chatbot = OllamaChatBot()

# Set page config (do this only once, outside any function)
st.set_page_config(page_title="Training Dashboard", page_icon="🏋️‍♂️", layout="centered")

if not st.session_state.get("logged_in"):
    st.warning("You must register first.")
    st.switch_page("pages/Register.py")

#st.set_page_config(page_title="Home", page_icon="🏠")

if not st.session_state.get("logged_in"):
    st.warning("You must log in first.")
    st.switch_page("pages/Login.py")

st.title("🏠 Welcome to the Home Page!")

if st.button("Log out"):
    st.session_state.logged_in = False
    st.switch_page("pages/Login.py")

# CSS
st.markdown("""
    <style>
        .main-title {
            font-size: 2.5em;
            font-weight: bold;
            text-align: center;
            color: #F78FB3;
        }
        .section-header {
            font-size: 1.6em;
            margin-top: 2rem;
            font-weight: bold;
            color: #EC407A;
        }
        .chat-bubble-user {
            background-color: #fce4ec;
            padding: 1rem;
            border-radius: 10px;
            margin-bottom: 0.5rem;
            color: #880e4f;
            border: 1px solid #f8bbd0;
        }
        .chat-bubble-bot {
            background-color: #f8bbd0;
            padding: 1rem;
            border-radius: 10px;
            margin-bottom: 1rem;
            color: #4a148c;
            border: 1px solid #f48fb1;
        }
        .stButton>button {
            background-color: #262626;
            color: white;
            border-radius: 8px;
            padding: 0.5em 1em;
            border: none;
        }
        .stButton>button:hover {
            color: #ec407a;
        }
        .stTextInput>div>div>input {
            background-color: #262626;
            color: #EFF1ED;
        }
        .stSelectbox>div>div>div>div {
            color: #fce4ec;
        }
        .stDataFrame {
            border: 1px solid #f8bbd0;
            border-radius: 8px;
        }
    </style>
""", unsafe_allow_html=True)

# Title and Prompt
st.markdown('<div class="main-title">Welcome to SportsTracker Assistant!</div>', unsafe_allow_html=True)
st.markdown("### Ask me anything about exercises, training, or wellness💗")

# Chat Input
with st.form("chat_form", clear_on_submit=True):
    question = st.text_input(
        "Your question",
        placeholder="e.g. What’s a good routine for legs?",
        label_visibility="collapsed"
    )
    submitted = st.form_submit_button("Send 💬")

if submitted and question.strip() != "":
    st.markdown(f'<div class="chat-bubble-user">👤 <b>You:</b><br>{question}</div>', unsafe_allow_html=True)
    with st.spinner("🤔 Thinking..."):
        try:
            response = chatbot.chat(question)
            answer = response
        except Exception as e:
            answer = f"🚨 Could not connect to the chatbot backend.<br><code>{e}</code>"

    st.markdown(f'<div class="chat-bubble-bot">💗 <b>SportsTracker Assistant:</b><br>{answer}</div>', unsafe_allow_html=True)

# Statistics & Trends
st.markdown('<div class="section-header">📊 Statistics & Training Trends</div>', unsafe_allow_html=True)
st.markdown("Choose a statistic you'd like to explore:")

stat_options = [
    "🏆 Top 3 teams with the most championships won",
    "🔥 Count of teams per sport",
    "💯 Rank of sports based on the number of registered athletes",
    "⏱️ Teams with the highest championship victories",
    "🏋️‍♂️ Top 5 most performed exercises.",
    "💪 List exercises targeting a specific muscle",
    "🦾 Exercises that target the highest number of different muscle groups.",
]

endpoint_map = {
    stat_options[0]: "https://db-term-project-838448ac7a11.herokuapp.com/teams/top-teams",
    stat_options[1]: "https://db-term-project-838448ac7a11.herokuapp.com/teams/sports-distribution",
    stat_options[2]: "https://db-term-project-838448ac7a11.herokuapp.com/sports/popularity",
    stat_options[3]: "https://db-term-project-838448ac7a11.herokuapp.com/championships/most-wins",
    stat_options[4]: "https://db-term-project-838448ac7a11.herokuapp.com/exercises/most-performed",
    stat_options[5]: "https://db-term-project-838448ac7a11.herokuapp.com/exercises/muscle-group",
    stat_options[6]: "https://db-term-project-838448ac7a11.herokuapp.com/exercises/most-complex",
}

selected_query = st.selectbox("📌 Select a query", stat_options)
muscle_text = ""

if selected_query == stat_options[5]:
    muscle_text = st.text_input("Enter muscle group (e.g. biceps)")

if st.button("📈 Show Stats"):
    st.info(f"🔍 Showing data for: **{selected_query}**")
    url = endpoint_map[selected_query]
    params = {}
    if selected_query == stat_options[5]:
        if not muscle_text:
            st.warning("Please enter a muscle group.")
            st.stop()
        params = {"muscle": muscle_text}
    try:
        response = requests.get(url, params=params)
        if response.status_code == 200:
            data = response.json()
            if isinstance(data, dict):
                data = [data]
            df = pd.DataFrame(data)
            st.dataframe(df)
            if not df.empty and len(df.columns) > 1:
                if selected_query == stat_options[0]:
                    df.set_index("name", inplace=True)
                    st.bar_chart(df["championships_won"])
                elif selected_query == stat_options[1]:
                    df_sorted = df.sort_values(by="team_count", ascending=False)
                    df_sorted.set_index("sport", inplace=True)
                    st.bar_chart(df_sorted["team_count"])
                elif selected_query == stat_options[2]:
                    df_sorted = df.sort_values(by="athlete_count", ascending=False)
                    df_sorted = df_sorted.set_index("sport")
                    st.bar_chart(df_sorted["athlete_count"])
                elif selected_query == stat_options[3]:
                    df_sorted = df.sort_values("total_wins", ascending=False).set_index("name")
                    st.bar_chart(df_sorted[["total_wins"]])
                elif selected_query == stat_options[4]:
                    df_sorted = df.sort_values("sports_related", ascending=False).set_index("name")
                    st.bar_chart(df_sorted[["sports_related"]])
                elif selected_query == stat_options[6]:
                    df["muscle_group_count"] = df["muscle_groups"].apply(len)
                    df.set_index("name", inplace=True)
                    st.bar_chart(df[["muscle_group_count"]])
        else:
            st.error(f"API Error: {response.status_code}")
    except Exception as e:
        st.error(f"Request failed: {e}")

# Footer
st.markdown("---")
st.caption("databaseintro-sportstracker-spring2025-lasbestiasencalculo")