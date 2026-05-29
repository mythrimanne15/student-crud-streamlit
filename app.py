import streamlit as st
import mysql.connector
import pandas as pd

# MySQL Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="mahi8639",
    database="student_db"
)

cursor = conn.cursor()

st.title("Student CRUD Operations")

menu = ["Create", "Read", "Update", "Delete"]
choice = st.sidebar.selectbox("Menu", menu)

# CREATE
if choice == "Create":

    st.subheader("Add Student")

    name = st.text_input("Enter Name")
    age = st.number_input("Enter Age", min_value=1, max_value=100)
    course = st.text_input("Enter Course")

    if st.button("Add Student"):

        query = "INSERT INTO students(name, age, course) VALUES(%s, %s, %s)"
        values = (name, age, course)

        cursor.execute(query, values)
        conn.commit()

        st.success("Student Added Successfully")


# READ
elif choice == "Read":

    st.subheader("View Students")

    query = "SELECT * FROM students"
    cursor.execute(query)

    data = cursor.fetchall()

    df = pd.DataFrame(data, columns=["ID", "Name", "Age", "Course"])

    st.dataframe(df)


# UPDATE
elif choice == "Update":

    st.subheader("Update Student")

    id = st.number_input("Enter Student ID", min_value=1)

    new_name = st.text_input("New Name")
    new_age = st.number_input("New Age", min_value=1, max_value=100)
    new_course = st.text_input("New Course")

    if st.button("Update"):

        query = """
        UPDATE students
        SET name=%s, age=%s, course=%s
        WHERE id=%s
        """

        values = (new_name, new_age, new_course, id)

        cursor.execute(query, values)
        conn.commit()

        st.success("Student Updated Successfully")


# DELETE
elif choice == "Delete":

    st.subheader("Delete Student")

    id = st.number_input("Enter Student ID to Delete", min_value=1)

    if st.button("Delete"):

        query = "DELETE FROM students WHERE id=%s"

        cursor.execute(query, (id,))
        conn.commit()

        st.success("Student Deleted Successfully")