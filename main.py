import streamlit as st
import langchain_helper

st.title("Resturant name generator")

cuisine = st.sidebar.selectbox("Pick a cuisine",("Indian","Italian","Mexican","Mughlai","Chinese","Japanese","Korean"))

if cuisine:
    response = langchain_helper.generate_resturant_name_and_menu(cuisine)
    st.header(response['resturant_name'].strip())
    menu_items=response['menu_items'].strip().strip().split(",")
    st.write("Menu items")
    for item in menu_items:
        st.write("-", item)