# Interactive Widgets
# Radio Buttons

import streamlit as st
st.title("Radio Button Example")
gender = st.radio("Select Your Gender",["Male", "Female"])
st.write("Your Selection:", gender)


# Select Box
import streamlit as st
st.title("Course Selection")
course = st.selectbox("Choose Your Course",["Python", "JavaScript", "Web Development", "AI"])
st.write("Selected Course:", course)


# Multi select
import streamlit as st
st.title("Skills Selection")
skills = st.multiselect("Select Your Skills",
                        ["Python", "HTML", "CSS", "JavaScript", "React"])
st.write("Your Skills:", skills)

# Slider
import streamlit as st
st.title("Age Selector")
age = st.slider("Select Your Age",10, 60, 18)
st.write("Your Age:", age)


# Date Input
import streamlit as st
st.title("Date Selection")
date = st.date_input("Select Your Date")
st.write("Selected Date:", date)
