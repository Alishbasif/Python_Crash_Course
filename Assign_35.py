
import streamlit as st

st.title("Student Profile")

st.header("Personal Information")

st.subheader("Student Details")

st.write("Welcome to your Student Profile!")

st.text("I am a student learning Python and Streamlit.")

st.caption("MN Tech Academy")

st.markdown("""
### My Favorite Subjects

- Python
- Mathematics
- Business Studies
- Computer Science
""")

name = st.text_input("Enter Your Name")

age = st.number_input("Enter Your Age", min_value=1, max_value=100)

if st.button("Submit"):
    st.success("Profile Submitted Successfully!")
    st.write("Student Name:", name)
    st.write("Student Age:", age)
