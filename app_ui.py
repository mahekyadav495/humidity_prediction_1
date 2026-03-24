import streamlit as st
import pickle
model=pickle.load(open("model.pkl","rb"))
st.title("Humidity predicted")
exp=st.number_input("Enter temperature",min_value=20, max_value=100, value=20)
if st.button("predict"):
    result=model.predict([[exp]])
    st.write(f"predicted humidity: {int(result[0])}")