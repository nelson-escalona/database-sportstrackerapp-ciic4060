import streamlit as st
import requests
import bcrypt


st.set_page_config(page_title="Login", page_icon="🔐", layout="centered")

# Inject CSS
st.markdown(
    """
    <style>
        .login-title {
            font-size: 2.2em;
            font-weight: bold;
            text-align: center;
            color: #00BFFF;
            margin-bottom: 1.5rem;
        }
        .register-link {
            color: #AAAAAA;
            font-size: 0.9em;
            text-align: center;
            margin-top: 1rem;
        }
        .register-link a {
            color: #56C1FF;
            text-decoration: none;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="login-title">🔐 Login to Your Account</div>', unsafe_allow_html=True
)

# Login form
with st.form("login_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submitted = st.form_submit_button("Login")

if submitted:
    if not username or not password:
        st.error("⚠️ Please enter both username and password.")
    else:
        account_json = {
            "username": username,
            "password": password,
        }

        raw_response = requests.get(
            "https://db-term-project-838448ac7a11.herokuapp.com/login",
            json=account_json,
        )

        response = raw_response.json()

        if response["success"] == False and response["message"] == "Invalid Username":
            # Return Invalid Username Message
            st.session_state["logged_in"] = False
            st.error("❌ Invalid Username. Please try again.")
        elif response["success"] == False and response["message"] == "Invalid password":
            # Return Invalid Password Message
            st.session_state["logged_in"] = False
            st.error("❌ Invalid Password. Please try again.")
        elif response["success"] == True and response["message"] == "Login Successful":
            # Log In
            # Simulate successful login
            st.session_state["logged_in"] = True
            st.success(f"✅ Logged in as `{username}`")
            st.switch_page("pages/Home.py")  # ✅ Redirect

# Register link
st.markdown(
    """
    <div class="register-link">
        Don't have an account? <a href="/register" target="_self">Register here</a>
    </div>
    """,
    unsafe_allow_html=True,
)
