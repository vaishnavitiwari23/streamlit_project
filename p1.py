import streamlit as st


x = st.radio(
    label='Are you a student?',
    options=['Yes', 'No']
)

if x == 'Yes':
    st.write("Student")
else:
    st.write("Not a student")


st.title("Loan Approval Application")

name = st.text_input("Enter your name")
age = st.number_input("Enter your age")

if st.button("Check Eligibility"):
    if age < 18:
        st.write("You are not eligible for a loan")
    else:
        st.write("You are eligible for a loan")
        st.balloons()