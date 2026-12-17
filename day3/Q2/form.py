import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

st.title("Weather Application")

if "login" not in st.session_state:
    st.session_state.login = False

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Login"):
    if username == "admin" and password == "123":
        st.session_state.login = True
    else:
        st.error("Invalid Login")

if st.session_state.login:
    print(st.session_state.login )

    st.success("Login Successful")

    city = st.text_input("Enter City")

    if st.button("Get Weather"):
        url = "https://api.openweathermap.org/data/2.5/weather"
        api_key =os.getenv("key")

        params = {
            "q": city,
            "appid": api_key,
            "units": "metric"
        }

        resp = requests.get(url, params=params)
        data = resp.json()
       
        st.write(data)

    if st.button("Logout"):
        st.session_state.login = False
        st.success("Thank You!")
        st.rerun()