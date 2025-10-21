import streamlit as st
import requests
import bcrypt


st.set_page_config(page_title="Register", page_icon="📝", layout="centered")

# Styles
st.markdown(
    """
    <style>
        .main-title {
            font-size: 2.5em;
            font-weight: bold;
            text-align: center;
            color: #4CAF50;
            margin-bottom: 1rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Title
st.markdown('<div class="main-title">📝 Register Account</div>', unsafe_allow_html=True)
st.markdown("Fill in your details to create a new account.")


# Form starts
with st.form("register_form"):
    col1, col2 = st.columns(2)
    with col1:
        first_name = st.text_input("First Name")
    with col2:
        last_name = st.text_input("Last Name")

    username = st.text_input("Username")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    confirm_password = st.text_input("Confirm Password", type="password")

    submitted = st.form_submit_button("Register")

# Form logic
if submitted:
    if not all([first_name, last_name, username, email, password, confirm_password]):
        st.error("🚨 Please fill out all fields.")
    elif password != confirm_password:
        st.error("❌ Passwords do not match.")
    else:
        # 🔐 Hash the password with bcrypt
        hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

        account_json = {
            "username": username,
            "password": hashed_password,
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
        }

        response = requests.post(
            "https://db-term-project-838448ac7a11.herokuapp.com/login",
            json=account_json,
        )

        st.success(
            f"🎉 Account created for {first_name} {last_name}! Redirecting to Home..."
        )
        st.session_state.logged_in = True
        st.switch_page("pages/Home.py")
