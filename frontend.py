import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

st.title("Student Management System")

menu = st.sidebar.selectbox(
    "Select Operation",
    [
        "Add Student",
        "View All Students",
        "View Student",
        "Update Student",
        "Delete Student"
    ]
)

# ADD STUDENT
if menu == "Add Student":

    st.header("Add Student")

    student_id = st.text_input("Student ID")
    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1, step=1)
    grade = st.text_input("Grade")

    if st.button("Add Student"):

        data = {
            "name": name,
            "age": age,
            "grade": grade
        }

        response = requests.post(
            f"{BASE_URL}/students/{student_id}",
            json=data
        )

        if response.status_code == 200:
            st.success(response.json()["message"])
        else:
            st.error(response.json()["detail"])


# VIEW ALL STUDENTS
elif menu == "View All Students":

    st.header("All Students")

    response = requests.get(f"{BASE_URL}/students")

    if response.status_code == 200:
        students = response.json()

        if students:
            st.json(students)
        else:
            st.info("No students found")


# VIEW SINGLE STUDENT
elif menu == "View Student":

    st.header("View Student")

    student_id = st.text_input("Enter Student ID")

    if st.button("Get Student"):

        response = requests.get(
            f"{BASE_URL}/students/{student_id}"
        )

        if response.status_code == 200:
            st.json(response.json())
        else:
            st.error(response.json()["detail"])


# UPDATE STUDENT
elif menu == "Update Student":

    st.header("Update Student")

    student_id = st.text_input("Student ID")

    name = st.text_input("New Name")
    age = st.number_input(
        "New Age",
        min_value=0,
        step=1
    )

    grade = st.text_input("New Grade")

    if st.button("Update Student"):

        data = {}

        if name:
            data["name"] = name

        if age != 0:
            data["age"] = age

        if grade:
            data["grade"] = grade

        response = requests.put(
            f"{BASE_URL}/students/{student_id}",
            json=data
        )

        if response.status_code == 200:
            st.success(response.json()["message"])
        else:
            st.error(response.json()["detail"])


# DELETE STUDENT
elif menu == "Delete Student":

    st.header("Delete Student")

    student_id = st.text_input("Student ID")

    if st.button("Delete Student"):

        response = requests.delete(
            f"{BASE_URL}/students/{student_id}"
        )

        if response.status_code == 200:
            st.success(response.json()["message"])
        else:
            st.error(response.json()["detail"])