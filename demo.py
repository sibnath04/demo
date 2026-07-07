import streamlit as st
import pandas as pd

df = pd.read_excel("Online Platform.xlsx")

df.columns = df.columns.astype(str).str.strip()

st.title("Instructor Performance and Course Quality Evaluation")

st.write("Columns in Excel:", df.columns.tolist())

col1, col2, col3, col4 = st.columns(4)

col1.metric("Users", df["userID"].nunique())
col2.metric("Courses", df["CourseID"].nunique())
col3.metric("Avg Teacher Rating", round(df["TeacherRating"].mean(), 2))
col4.metric("Avg Course Rating", round(df["CourseRating"].mean(), 2))