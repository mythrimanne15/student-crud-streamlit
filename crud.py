import streamlit as st

import mysql.connector
dbconnection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="mahi8639",
    database="children"

)
curobj=dbconnection.cursor()

print("db connected successfully...")

st.title("hello welcome to sms portal")

options=st.sidebar.selectbox("choose operation",["c","r","u","d"])

if options =="c":
    st.subheader("Add New Student")
    with st.form("creating student"):
        st.text_input("name")
        st.number_input("age",min_value=18,max_value=35,step=1)
        st.form_submit_button("add student")
elif options == "r":
    st.subheader("read students")    
   