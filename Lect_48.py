# Charts and Data Visualization
# Line Chart

import streamlit as st
import pandas as pd

st.title("Monthly Sales")

data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Sales": [100, 150, 120, 200, 250]
}

df = pd.DataFrame(data)

st.line_chart(df, x="Month", y="Sales")

# Bar Chart
import streamlit as st
import pandas as pd

st.title("Student Marks")

data = {
    "Student": ["Ali", "Sara", "Ahmed", "Ayesha"],
    "Marks": [85, 90, 75, 95]
}

df = pd.DataFrame(data)

st.bar_chart(df, x="Student", y="Marks")


# # Area Chart
import streamlit as st
import pandas as pd

st.title("Monthly Revenue")

data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Revenue": [200, 300, 250, 400, 500]
}

df = pd.DataFrame(data)

st.area_chart(df, x="Month", y="Revenue")

# Matplotlib
import streamlit as st
import matplotlib.pyplot as plt

st.title("Student Marks Chart")

students = ["Ali", "Sara", "Ahmed", "Ayesha"]
marks = [85, 90, 75, 95]

fig, ax = plt.subplots()

ax.bar(students, marks)

ax.set_title("Student Marks")
ax.set_xlabel("Students")
ax.set_ylabel("Marks")

st.pyplot(fig)
