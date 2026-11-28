# Text Element

# import streamlit as st

# st.title("My Learning App")
# st.header("Python Course")
# st.subheader("Introduction")
# st.write("Welcome to Python Class!")
# st.text("Learning Streamlit is easy.")
# st.caption("This is a simple caption.")
# st.divider()


# Markdown Formatting
# import streamlit as st

# st.title("My Dashboard")
# st.markdown("**Welcome Students!**")
# st.markdown("*Keep Learning Python*")
# st.markdown("""
# ### My Courses

# - Python
# - Streamlit
# - Data Science
# """)
# st.markdown("[Google](https://google.com)")

# Input Widgets
# import streamlit as st

# st.title("Student Form")
# name = st.text_input("Enter Your Name")
# st.write("Your Name:", name)

#  Number Input
# import streamlit as st

# st.title("Age Checker")
# age = st.number_input(
#     "Enter Your Age",
#     min_value=1,
#     max_value=100
# )
# st.write("Your Age:", age)


# Button
import streamlit as st

st.title("Welcome App")

if st.button("Click Me"):
    st.success("Welcome to Streamlit!")

