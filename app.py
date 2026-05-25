import streamlit as st
import pandas as pd

df = pd.read_excel("employees.xlsx")

st.title("Excel Chatbot")

question = st.text_input("Ask your question")

if question:

    question = question.lower()

    found = False

    for index, row in df.iterrows():

        employee = str(row["Employee"]).lower()

        if employee in question:

            if "salary" in question:
                st.write(f"{row['Employee']} salary is {row['Salary']}")
                found = True

            elif "department" in question:
                st.write(f"{row['Employee']} works in {row['Department']}")
                found = True

            elif "location" in question:
                st.write(f"{row['Employee']} works in {row['Location']}")
                found = True

    if not found:
        st.write("Answer not found")