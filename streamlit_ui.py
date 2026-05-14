import streamlit as st
from pathlib import Path
import os


st.set_page_config(page_title="CRUD Operations", layout="centered")

st.title("📁 CRUD Operations System")


# -----------------------------ṇ
# SIDEBAR MENU
# -----------------------------
menu = st.sidebar.selectbox(
    "Select Operation",
    (
        "Create File",
        "Read File",
        "Update File",
        "Delete File",
        "Create Folder",
        "Delete Folder"
    )
)


# -----------------------------
# CREATE FILE
# -----------------------------
if menu == "Create File":

    st.header("Create File")

    file_name = st.text_input("Enter file name")
    content = st.text_area("Enter file content")

    if st.button("Create"):

        p = Path(file_name)

        if p.exists():
            st.warning("File already exists")

        else:
            with open(file_name, 'w') as file:
                file.write(content)

            st.success("File created successfully")


# -----------------------------
# READ FILE
# -----------------------------
elif menu == "Read File":

    st.header("Read File")

    file_name = st.text_input("Enter file name")

    if st.button("Read"):

        p = Path(file_name)

        if p.exists():

            with open(file_name, 'r') as file:
                content = file.read()

            st.text_area("File Content", content, height=300)

        else:
            st.error("File does not exist")


# -----------------------------
# UPDATE FILE
# -----------------------------
elif menu == "Update File":

    st.header("Update File")

    file_name = st.text_input("Enter file name")
    content = st.text_area("Enter new content")

    if st.button("Update"):

        p = Path(file_name)

        if p.exists():

            with open(file_name, 'w') as file:
                file.write(content)

            st.success("File updated")

        else:
            st.error("File does not exist")


# -----------------------------
# DELETE FILE
# -----------------------------
elif menu == "Delete File":

    st.header("Delete File")

    file_name = st.text_input("Enter file name")

    if st.button("Delete"):

        p = Path(file_name)

        if p.exists():

            os.remove(file_name)

            st.success("File deleted")

        else:
            st.error("File does not exist")


# -----------------------------
# CREATE FOLDER
# -----------------------------
elif menu == "Create Folder":

    st.header("Create Folder")

    folder_name = st.text_input("Enter folder name")

    if st.button("Create Folder"):

        p = Path(folder_name)

        if p.exists():
            st.warning("Folder already exists")

        else:
            p.mkdir()

            st.success("Folder created")


# -----------------------------
# DELETE FOLDER
# -----------------------------
elif menu == "Delete Folder":

    st.header("Delete Folder")

    folder_name = st.text_input("Enter folder name")

    if st.button("Delete Folder"):

        p = Path(folder_name)

        if p.exists():

            p.rmdir()

            st.success("Folder deleted")

        else:
            st.error("Folder does not exist")