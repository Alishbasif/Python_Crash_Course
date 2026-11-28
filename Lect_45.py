# import streamlit as st

# st.title("Course Registration")
# confirm = st.checkbox("I want to join Python Course")

# if confirm:
#     st.success("Registration Confirmed!")
# else:
#     st.warning("Please confirm your choice.")

# Interactive Widgets
# Radio Button
# import streamlit as st

# st.title("Radio Button Example")
# gender = st.radio("Select Your Gender",["Male", "Female"])
# st.write("Your Selection:", gender)



# Select Box
# import streamlit as st

# st.title("Course Selection")
# course = st.selectbox("Choose Your Course",["Python", "JavaScript", "Web Development", "AI"])
# st.write("Selected Course:", course)

# Multi select
import streamlit as st

st.title("Skills Selection")
skills = st.multiselect("Select Your Skills",["Python", "HTML", "CSS", "JavaScript", "React"])
st.write("Your Skills:", skills)