import streamlit as st
import pandas as pd
import pickle
import plotly.express as px
from reportlab.pdfgen import canvas
from io import BytesIO


# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="wide"
)


# ---------------- CUSTOM CSS ---------------- #

st.markdown(
    """
    <style>

    .stApp {
        background: linear-gradient(135deg,#0f172a,#111827);
        color:white;
    }

    h1 {
        text-align:center;
        color:#60a5fa;
    }

    h2,h3 {
        color:#93c5fd;
    }

    div[data-testid="stMetric"] {
        background:#1e293b;
        padding:20px;
        border-radius:15px;
    }

    .stButton button {
        width:100%;
        height:45px;
        border-radius:10px;
        background:#2563eb;
        color:white;
        font-size:18px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ---------------- LOAD MODEL & DATA ---------------- #

with open("student_performance_model.pkl","rb") as file:
    model = pickle.load(file)


df = pd.read_csv("student_data.csv")


accuracy = 91.81


# ---------------- SIDEBAR ---------------- #

st.sidebar.title("🎓 Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
        "🏠 Home",
        "📊 Dataset",
        "ℹ️ About"
    ]
)


# ---------------- HOME PAGE ---------------- #

if page == "🏠 Home":

    st.title("🎓 Student Performance Prediction System")

    st.markdown(
        """
        <h3 style='text-align:center'>
        🤖 AI Powered Academic Performance Analyzer
        </h3>
        """,
        unsafe_allow_html=True
    )


    st.divider()


    col1,col2,col3 = st.columns(3)


    with col1:
        st.metric(
            "📚 Dataset Records",
            len(df)
        )


    with col2:
        st.metric(
            "🤖 Model Accuracy",
            f"{accuracy}%"
        )


    with col3:
        st.metric(
            "📈 Algorithm",
            "Linear Regression"
        )


    st.divider()


    st.subheader("👤 Student Information")


    col1,col2 = st.columns(2)


    with col1:

        name = st.text_input(
            "Student Name"
        )

        roll = st.text_input(
            "Roll Number"
        )


    with col2:

        branch = st.selectbox(
            "Branch",
            [
                "CSE",
                "IT",
                "ECE",
                "ME",
                "EE"
            ]
        )

        semester = st.selectbox(
            "Semester",
            [1,2,3,4,5,6,7,8]
        )


    st.subheader("📚 Academic Details")


    attendance = st.slider(
        "Attendance (%)",
        0,
        100,
        80
    )


    assignment = st.slider(
        "Assignment Marks",
        0,
        100,
        75
    )


    internal = st.slider(
        "Internal Marks",
        0,
        100,
        70
    )


    study = st.slider(
        "Study Hours",
        0,
        10,
        4
    )


    if st.button("🎯 Predict Performance"):


        prediction = model.predict(
            [
                [
                    attendance,
                    assignment,
                    internal,
                    study
                ]
            ]
        )[0]


        st.success(
            "Prediction Completed Successfully"
        )

        st.markdown(
    f"""
    <div style="
    background-color:#1e293b;
    padding:25px;
    border-radius:15px;
    border:1px solid #334155;
    ">

    <h2 style="color:#60a5fa;text-align:center;">
    📋 Student Performance Report
    </h2>

    <hr>

    <p><b>👤 Student Name:</b> {name}</p>

    <p><b>🆔 Roll Number:</b> {roll}</p>

    <p><b>🎓 Branch:</b> {branch}</p>

    <p><b>📚 Semester:</b> {semester}</p>

    <hr>

    <h3 style="color:#93c5fd;">
    📚 Academic Details
    </h3>

    <p>📌 Attendance: {attendance}%</p>

    <p>📌 Assignment Marks: {assignment}</p>

    <p>📌 Internal Marks: {internal}</p>

    <p>📌 Study Hours: {study} hours</p>

    </div>
    """,
    unsafe_allow_html=True
)

        col1,col2 = st.columns(2)


        with col1:

            st.metric(
                "🎯 Predicted Final Marks",
                f"{prediction:.2f}"
            )


        with col2:


            if prediction >= 90:
                grade = "A+"
                status = "🏆 Excellent Performance"

            elif prediction >= 80:
                grade = "A"
                status = "🥇 Very Good Performance"

            elif prediction >= 70:
                grade = "B"
                status = "👍 Good Performance"

            elif prediction >= 50:
                grade = "C"
                status = "🙂 Average Performance"

            else:
                grade = "D"
                status = "⚠ Needs Improvement"


            st.metric(
    "🏅 Grade",
    grade
)

            st.success(status)
            report = BytesIO()

            pdf = canvas.Canvas(report)

            pdf.drawString(
        100,
        750,
        "Student Performance Report"
    )

            pdf.drawString(
        100,
        720,
        f"Student Name: {name}"
    )

            pdf.drawString(
        100,
        700,
        f"Roll Number: {roll}"
    )

            pdf.drawString(
        100,
        680,
        f"Branch: {branch}"
    )

            pdf.drawString(
        100,
        660,
        f"Semester: {semester}"
    )

            pdf.drawString(
        100,
        620,
        f"Predicted Marks: {prediction:.2f}"
    )

            pdf.drawString(
        100,
        600,
        f"Grade: {grade}"
    )

            pdf.save()

            report.seek(0)


            st.download_button(
        label="📄 Download Report PDF",
        data=report,
        file_name="Student_Performance_Report.pdf",
        mime="application/pdf"
    )

# ---------------- DATASET PAGE ---------------- #

elif page == "📊 Dataset":


    st.title(
        "📊 Student Dataset Analysis"
    )


    st.dataframe(
        df,
        use_container_width=True
    )


    st.subheader(
        "📈 Attendance vs Final Marks"
    )


    fig = px.scatter(
        df,
        x="Attendance",
        y="Final_Marks",
        title="Attendance Impact on Marks"
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )


    st.subheader(
        "📚 Study Hours vs Final Marks"
    )


    fig2 = px.scatter(
        df,
        x="Study_Hours",
        y="Final_Marks",
        title="Study Hours Impact on Marks"
    )


    st.plotly_chart(
        fig2,
        use_container_width=True
    )


    st.subheader(
        "🤖 Feature Importance"
    )


    importance_df = pd.DataFrame(
        {
            "Feature":
            [
                "Attendance",
                "Assignment",
                "Internal",
                "Study Hours"
            ],

            "Importance":
            model.coef_
        }
    )


    fig3 = px.bar(
        importance_df,
        x="Feature",
        y="Importance",
        title="Factors Affecting Performance"
    )


    st.plotly_chart(
        fig3,
        use_container_width=True
    )


# ---------------- ABOUT PAGE ---------------- #

else:


    st.title(
        "ℹ️ About Project"
    )


    st.write(
        """
        ## Student Performance Prediction System

        This project uses Machine Learning to predict
        student final marks based on academic factors.

        ### Technologies Used

        • Python

        • Streamlit

        • Machine Learning

        • Linear Regression

        • Pandas

        • Plotly


        ### Developed By

        Riya Gupta
        """
    )