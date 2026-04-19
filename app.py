import streamlit as st
import pandas as pd

st.set_page_config(page_title="ECET Predictor", layout="wide")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    color: white;
}

.main-title {
    font-size: 40px;
    font-weight: bold;
    text-align: center;
    color: #4ade80;
    margin-bottom: 20px;
}

label { color: white !important; }

input, .stNumberInput input {
    background-color: white !important;
    color: black !important;
}

div[data-baseweb="select"],
div[role="listbox"] {
    background-color: white !important;
    color: black !important;
}

div.stButton > button {
    background-color: #4ade80;
    color: black !important;
    font-weight: bold;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
}

div.stButton > button:hover {
    background-color: #22c55e;
}

.card {
    background: linear-gradient(145deg, #1e293b, #334155);
    padding: 15px;
    border-radius: 12px;
    margin: 10px 0;
    box-shadow: 0px 0px 10px rgba(0,0,0,0.4);
}

.safe { border-left: 6px solid #00ff9c; }
.moderate { border-left: 6px solid #ffc107; }
.low { border-left: 6px solid #ff4d4d; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🎓 ECET Smart Admission Predictor</div>', unsafe_allow_html=True)

data = pd.read_csv("dataset.csv")

col1, col2 = st.columns(2)

with col1:
    rank = st.number_input("Enter Rank", min_value=1)
    special = st.selectbox("Special Category", ["None","PH","NCC","CAP","SPORTS"])
    category = st.selectbox("Category", ["OC","BC-A","BC-B","BC-C","BC-D","BC-E","SC","ST"])

with col2:
    branch = st.selectbox("Branch", sorted(data['Branch'].unique()))
    gender = st.selectbox("Gender", ["Male","Female"])

bc_group = ["BC-A","BC-B","BC-C","BC-D","BC-E"]

if st.button("🚀 Predict Colleges"):

    high, medium, low = [], [], []

    for _, row in data.iterrows():

        match = (category in bc_group and row['Category'] in bc_group) or (row['Category'] == category)

        if row['Branch'] == branch and match:

            cutoff = row['Last_Rank']
            ratio = rank / cutoff

            if ratio <= 0.7:
                high.append(row['College'])
            elif ratio <= 1.2:
                medium.append(row['College'])
            else:
                low.append(row['College'])

    high, medium, low = list(set(high)), list(set(medium)), list(set(low))

    st.markdown("## 🎯 Chances of Getting Seat")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("### 🔥 High Chances")
        for col in high or ["No colleges"]:
            st.markdown(f'<div class="card safe">🎓 {col}</div>', unsafe_allow_html=True)

    with c2:
        st.markdown("### ⚡ Medium Chances")
        for col in medium or ["No colleges"]:
            st.markdown(f'<div class="card moderate">🎓 {col}</div>', unsafe_allow_html=True)

    with c3:
        st.markdown("### ❌ Low Chances")
        for col in low or ["No colleges"]:
            st.markdown(f'<div class="card low">🎓 {col}</div>', unsafe_allow_html=True)