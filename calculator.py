import streamlit as st 
st.title("BMW CALCULATOR")

#streanlit run filename.py
name=st.text_input("ENter Name:--")
age=st.number_input("ENTER Age:--")
hight=st.number_input("ENTER Height:--")

import streamlit as st

st.title("BMI Calculator")

# User Input
weight = st.number_input("Enter your weight (kg)", min_value=1.0)
height = st.number_input("Enter your height (meters)", min_value=0.1)

# BMI Calculation
if st.button("Calculate BMI"):
    bmi = weight / (height ** 2)

    st.success(f"Your BMI is: {bmi:.2f}")

    # BMI Category
    if bmi < 18.5:
        st.info("Category: Underweight")
    elif bmi < 24.9:
        st.info("Category: Normal Weight")
    elif bmi < 29.9:
        st.warning("Category: Overweight")
    else:
        st.error("Category: Obese")