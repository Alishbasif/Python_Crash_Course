# # Layout and Page Organization
# # 1- Columns

# import streamlit as st

# st.title("My Dashboard")

# col1, col2 = st.columns(2)

# with col1:
#     st.header("Left Column")
#     st.write("Welcome!")

# with col2:
#     st.header("Right Column")
#     st.write("Hello Students!")


# # 
# col1, col2, col3 = st.columns(3)

# with col1:
#     st.metric("Students", 25)

# with col2:
#     st.metric("Courses", 4)

# with col3:
#     st.metric("Projects", 10)

# Side Bars
# import streamlit as st

# st.title("My App")

# st.sidebar.title("Menu")
# page = st.sidebar.selectbox(
#     "Choose a page",
#     ["Home", "About", "Contact"]
# )

# st.write("You selected:", page)


# # Tabs
# import streamlit as st

# st.title("Student Portal")

# tab1, tab2, tab3 = st.tabs(
#     ["Home", "Courses", "Contact"]
# )

# with tab1:
#     st.write("Welcome to the portal!")

# with tab2:
#     st.write("Available courses: Python, AI")

# with tab3:
#     st.write("Email: student@example.com")

import streamlit as st

st.title("Student Information")

with st.container():
    st.subheader("Personal Details")
    st.write("Name: Ayesha")
    st.write("Course: Python")

with st.container():
    st.subheader("Progress")
    st.write("Course progress: 60%")

# Expanders
import streamlit as st

st.title("FAQs")

with st.expander("What is Python?"):
    st.write("Python is a programming language.")

with st.expander("What is Streamlit?"):
    st.write("Streamlit helps build web apps with Python.")
