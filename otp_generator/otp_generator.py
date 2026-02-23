import streamlit as st
import random
from plyer import notification

#title of the project
st.title("Otp Generator 🔏")

#creating button
if st.button("generate otp"):
    otp=random.randint(1000,9999)

    st.success(f"your otp iss: {otp}")
    st.code(otp,language='text')

    #notification
    notification.notify(
        title='your otp',
        message=f'your otp is {otp} do not share this',
        app_name='otp generator',
        timeout=10,
    )
