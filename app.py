import streamlit as st
import numpy as np
import pickle
import pandas as pd
import os
import boto3

st.set_page_config(page_title="Placement Prediction",layout="centered")

st.title("Student Placement Prediction System")

model=None

bucket_name = "student-placement-bucket"
file_key = "model.pkl"

try:
    # Create S3 client (uses IAM role attached to EC2 instance)
    s3 = boto3.client("s3")

    # Retrieve the object from S3
    response = s3.get_object(Bucket=bucket_name, Key=file_key)
    body = response['Body'].read()

    # Load the pickle object
    model = pickle.loads(body)

    st.success("Model Loaded Successfully from S3")

except Exception as e:
    st.error(f"Failed to load model: {e}")




if model:

    input_method = st.radio("Select input method:", ["Upload CSV file", "Fill manually"])
    if input_method == "Upload CSV file":
        # Define required columns
        required_cols = [
            "IQ",
            "Prev_Sem_Result",
            "CGPA",
            "Academic_Performance",
            "Internship_Experience",
            "Extra_Curricular_Score",
            "Communication_Skills",
            "Projects_Completed"
        ]

        # Create empty template CSV
        sample_data = pd.DataFrame(columns=required_cols)

        # Provide download button for template
        st.download_button(
            label="📥 Download CSV Template",
            data=sample_data.to_csv(index=False),
            file_name="academic_data_template.csv",
            mime="text/csv"
        )


        uploaded_file = st.file_uploader("Upload your CSV file", type="csv")
        if uploaded_file is not None:
            try:
                df = pd.read_csv(uploaded_file)
                st.success("✅ File uploaded successfully!")

                if all(col in df.columns for col in required_cols):
                    st.write("Data Preview:")
                    st.dataframe(df)

                    # Assign to variables
                    iq = df["IQ"].iloc[0]
                    pre_sem_res = df["Prev_Sem_Result"].iloc[0]
                    cgpa = df["CGPA"].iloc[0]
                    performance = df["Academic_Performance"].iloc[0]
                    internship = df["Internship_Experience"].iloc[0]
                    extraCur = df["Extra_Curricular_Score"].iloc[0]
                    comm = df["Communication_Skills"].iloc[0]
                    proj = df["Projects_Completed"].iloc[0]


                    intern = 1 if internship == 'Yes' else 0
                    input_data = np.array([[iq, pre_sem_res, cgpa, performance, intern, extraCur, comm, proj]])
                    st.write("✅ Data loaded from file!")

                else:
                    st.error(f"❌ Missing required columns: {required_cols}")

            except Exception as e:
                st.error(f"❌ Error reading file: {e}")

    elif input_method == "Fill manually":

        st.write("Fill the data manually")

        st.header("Enter Student info")
        iq = st.number_input("IQ",min_value=0,max_value=200)
        pre_sem_res =  st.number_input("Prev_Sem_Result",min_value=0,max_value=10)
        cgpa = st.number_input("CGPA",min_value=0,max_value=10)
        performance = st.number_input("Academic_Performance",min_value=0,max_value=10)
        extraCur = st.number_input("Extra_Curricular_Score", min_value=0, max_value=10)
        comm = st.number_input("Communication_Skills", min_value=0, max_value=10)
        proj = st.number_input("Projects_Completed", min_value=0)
        internship = st.selectbox("Internship_Experience",['Yes','No'])

        intern = 1 if internship=='Yes' else 0

        input_data=np.array([[iq,pre_sem_res,cgpa,performance,intern,extraCur,comm,proj]])
    if st.button("Predict"):
        try:
            prediction = model.predict(input_data)[0]
            result = "Placement Assured" if prediction == 1 else "Not Assured"
            st.success(result)
        except Exception as e:
            st.error(f"Prediction failes : {e}")
