
import streamlit as st
import pandas as pd

st.title("Student Performance Dashboard")

st.write("Welcome to our student performance analysis system!")

# Student data
data = {
    "Student": ["Ahmed", "Sara", "Mona", "Ali", "Noor"],
    "Grade": [85, 92, 67, 45, 78]
}

# Create a table
df = pd.DataFrame(data)

st.subheader("Students Grades")
st.dataframe(df)

# Calculate statistics
average = df["Grade"].mean()

passed = (df["Grade"] >= 50).sum()

failed = (df["Grade"] < 50).sum()

# Display statistics
st.subheader("Performance Statistics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Average Grade", round(average, 2))

with col2:
    st.metric("Passed Students", passed)

with col3:
    st.metric("Failed Students", failed)

st.subheader("Students Grades Comparison")

st.bar_chart(df, x="Student", y="Grade")

st.subheader("Upload Student Data")

uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type=["csv"]
)
