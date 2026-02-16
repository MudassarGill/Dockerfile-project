# here we make a simple project using streamlit where user enter the number and this make a table for it
import streamlit as st

st.title("Table Generator")
st.write("Enter a number and I will generate a table for it")

number = st.number_input("Enter a number")

if number:
    st.write("Table for", number)
    for i in range(1, 11):
        st.write(number, "x", i, "=", number * i)