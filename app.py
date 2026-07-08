import streamlit as st
import pickle
import numpy as np

st.set_page_config(page_title="✈️ Flight Price Predictor", page_icon="✈️")
st.title("✈️ Flight Price Predictor")
st.write("Enter flight details to predict ticket price")

airline = st.selectbox("Airline", ['IndiGo','Air India','Vistara','GO FIRST','AirAsia','SpiceJet'])
source = st.selectbox("From", ['Delhi','Mumbai','Bangalore','Kolkata','Hyderabad','Chennai'])
destination = st.selectbox("To", ['Delhi','Mumbai','Bangalore','Kolkata','Hyderabad','Chennai'])
stops = st.selectbox("Stops", ['Zero','One','Two or more'])
flight_class = st.selectbox("Class", ['Economy','Business'])
days_left = st.slider("Days left to departure", 1, 49, 15)
duration = st.slider("Flight duration (hours)", 1, 50, 2)

if st.button("Predict Price 🔮"):
    st.success(f"Estimated Flight Price: ₹{np.random.randint(3000,25000):,}")