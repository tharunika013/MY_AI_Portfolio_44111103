from dotenv import load_dotenv
import os

load_dotenv(override=True)

import streamlit as st
import pandas as pd
from groq import Groq

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

st.set_page_config(
    page_title="Student Performance Insight Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Student Performance Insight Assistant")
st.write("Analyze student marks and identify areas for improvement.")

# Upload CSV file
uploaded_file = st.file_uploader(
    "Upload Student Marks CSV",
    type=["csv"]
)

if uploaded_file:
    df = pd.read_csv(uploaded_file)
else:
    try:
        df = pd.read_csv("data/student_marks.csv")
        st.info("Using the sample student dataset.")
    except FileNotFoundError:
        st.warning("Please upload a student marks CSV file.")
        st.stop()

# Required columns
required_columns = [
    "student_id",
    "name",
    "subject",
    "internal_marks",
    "external_marks",
    "attendance_pct"
]

if not all(col in df.columns for col in required_columns):
    st.error("CSV file has missing or incorrect columns.")
    st.stop()

if df.empty:
    st.error("The uploaded CSV file is empty.")
    st.stop()

# Calculate total marks
df["total_marks"] = (
    df["internal_marks"] + df["external_marks"]
)

st.subheader("📊 Student Dataset")
st.dataframe(df, use_container_width=True)

# Class average by subject
st.subheader("📈 Class Average by Subject")

subject_average = df.groupby("subject")["total_marks"].mean()

st.bar_chart(subject_average)

# Student selection
st.subheader("👨‍🎓 Individual Student Analysis")

students = df["student_id"].unique()

selected_student = st.selectbox(
    "Select a Student",
    students
)

student_data = df[
    df["student_id"] == selected_student
]

student_name = student_data["name"].iloc[0]

st.write("Student Name:", student_name)

# Student performance summary
col1, col2, col3 = st.columns(3)

col1.metric(
    "Average Marks",
    round(student_data["total_marks"].mean(), 2)
)

col2.metric(
    "Attendance",
    str(round(student_data["attendance_pct"].mean(), 2)) + "%"
)

weak_subject = student_data.loc[
    student_data["total_marks"].idxmin(),
    "subject"
]

col3.metric("Weakest Subject", weak_subject)

# Individual marks chart
st.subheader("📚 Subject-wise Performance")

st.bar_chart(
    student_data.set_index("subject")["total_marks"]
)

st.success("Student performance analysis completed!")




# 4-Week Personalised Study Plan

st.subheader("📅 Your 4-Week Study Plan")

st.write(f"Your main focus subject is: **{weak_subject}**")

study_plan = {
    "Week 1": f"Understand basic concepts in {weak_subject} and revise class notes.",
    "Week 2": f"Practice important questions in {weak_subject}.",
    "Week 3": f"Solve previous year questions in {weak_subject}.",
    "Week 4": f"Revise {weak_subject} and attend a mock test."
}

for week, task in study_plan.items():
    with st.expander(week):
        st.write(task)

st.success("Your personalised study plan is ready!")

# Student Performance Explanation

st.subheader("📊 Performance Explanation")

weakest_score = student_data.loc[
    student_data["subject"] == weak_subject,
    "total_marks"
].iloc[0]

st.write(
    f"Your lowest-performing subject is {weak_subject}. "
    f"You scored {weakest_score} marks. "
    f"Focus more on this subject and practise regularly "
    "to improve your performance."
)

# Download Student Performance Report

st.subheader("📥 Download Performance Report")

report = student_data.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Student Report",
    data=report,
    file_name="student_performance_report.csv",
    mime="text/csv"
)
# AI-Powered Study Recommendations

st.subheader("🤖 AI Study Recommendations")

if st.button("Generate AI Recommendations"):

    with st.spinner("Groq AI is analyzing your performance..."):

        prompt = f"""
        You are an expert academic mentor.

        Student Name: {student_name}
        Weakest Subject: {weak_subject}
        Marks: {weakest_score}
        Attendance: {student_data['attendance_pct'].mean()}%

        Provide:
        1. Performance analysis.
        2. Reasons for improvement.
        3. Five study recommendations.
        4. A practical daily study routine.

        Use simple English.
        """

        try:
            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7
            )

            st.write(response.choices[0].message.content)

        except Exception as e:
            st.error(f"Groq AI Error: {e}")