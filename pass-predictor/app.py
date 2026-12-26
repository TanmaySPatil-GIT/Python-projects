from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

# Look for the model in the same folder as this file
model = joblib.load(Path(__file__).parent / "pass_model.pkl")

st.title("Pass/Fail Predictor")
st.caption("Practice project trained on made-up data.")

hours = st.number_input("Study hours", 0.0, 12.0, 4.0)
attendance = st.slider("Attendance %", 0, 100, 75)

if st.button("Predict"):
    new = pd.DataFrame({"Hours": [hours], "Attendance": [attendance]})
    chance = model.predict_proba(new)[0][1]
    if chance >= 0.5:
        st.success(f"Pass (chance: {chance:.0%})")
    else:
        st.error(f"Fail (pass chance: {chance:.0%})")
