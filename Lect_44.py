
# Streamlit Text Elements


# 1- Text Element
import streamlit as st

st.title("My Learning App")
st.header("Python Course")
st.subheader("Introduction")
st.write("Welcome to Python Class!")
st.text("Learning Streamlit is easy.")
st.caption("This is a simple caption.")
st.divider()


# 2- Markdown Formatting
import streamlit as st

st.title("My Dashboard")
st.markdown("**Welcome Students!**")
st.markdown("*Keep Learning Python*")
st.markdown("""
### My Courses

- Python
- Streamlit
- Data Science
""")
st.markdown("[Google](https://google.com)")


# 3- Input Widgets
import streamlit as st

st.title("Student Form")
name = st.text_input("Enter Your Name")
st.write("Your Name:", name)


# 4- Number Input
import streamlit as st

st.title("Age Checker")
age = st.number_input(
    "Enter Your Age",
    min_value=1,
    max_value=100
)
st.write("Your Age:", age)


# 5- Button
import streamlit as st

st.title("Welcome App")

if st.button("Click Me"):
    st.success("Welcome to Streamlit!")
