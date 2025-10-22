import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Set page config
st.set_page_config(page_title="Raw to Clean Data - EDA", layout="wide")

# Title
st.title("📊 Raw to Clean Data Conversion with EDA created by Vinay")

# Upload CSV
uploaded_file = st.file_uploader(r"C:\Users\vinay\OneDrive\Desktop\EDA-PRAC.xlsx", type=["xlsx"])

if uploaded_file:
    df = pd.read_excel(uploaded_file)

    st.subheader("1️⃣ Raw Data Preview")
    st.dataframe(df.head())

    st.subheader("2️⃣ Basic Info")
    st.write("Shape:", df.shape)
    st.write("Columns:", df.columns.tolist())
    st.write("Null Values:")
    st.dataframe(df.isnull().sum())

    st.subheader("3️⃣ Data Cleaning Suggestions")
    if df.isnull().sum().sum() > 0:
        st.write("❗ Null values found. Consider dropping or filling them.")
    else:
        st.success("✅ No missing values found.")

    st.subheader("4️⃣ Summary Statistics")
    st.dataframe(df.describe())

   
    st.subheader("6️⃣ Visualize Any Column")
    column = st.selectbox("Select column to visualize", df.select_dtypes(include=['int64', 'float64', 'object']).columns)

    if df[column].dtype in ['int64', 'float64']:
        st.bar_chart(df[column].value_counts())
    else:
        st.bar_chart(df[column].value_counts().head(10))

else:
    st.info("Please upload a CSV file to begin.")