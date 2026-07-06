import streamlit as st
import pandas as pd
import pickle

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Diabetes Prediction Dashboard",
    page_icon="🩺",
    layout="wide"
)

# ---------------- LOAD MODEL ----------------

model = pickle.load(open("model.pkl", "rb"))
columns = pickle.load(open("columns.pkl", "rb"))

# ---------------- CSS ----------------

st.markdown("""
<style>

/* Whole Page */
.stApp{
    background:#EAF8FF;
}

/* Sidebar */
section[data-testid="stSidebar"]{
    background:#D8F2FF;
}

/* Header */
.header{
background:linear-gradient(90deg,#BDEFFF,#D9F7FF);
padding:35px;
border-radius:20px;
text-align:center;
box-shadow:0 5px 15px rgba(0,0,0,.12);
}

.title{
font-size:46px;
font-weight:bold;
color:#1565C0;
}

.subtitle{
font-size:22px;
color:#555;
}

/* Metric Cards */
div[data-testid="stMetric"]{
background:white;
padding:18px;
border-radius:15px;
box-shadow:0 3px 10px rgba(0,0,0,.12);
}

/* Input Boxes */
div[data-baseweb="select"]{
background:white;
border-radius:10px;
}

.stNumberInput input{
background:white;
border-radius:10px;
}

/* Predict Button */

.stButton>button{
background:#16A34A;
color:white;
height:55px;
width:100%;
font-size:20px;
font-weight:bold;
border:none;
border-radius:12px;
}

.stButton>button:hover{
background:#15803D;
color:white;
}

/* Footer */

.footer{
text-align:center;
font-size:18px;
color:#555;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.image(
        "https://img.icons8.com/color/96/heart-with-pulse.png",
        width=90
    )

    st.title("🩺 Diabetes Model")

    st.divider()

    st.subheader("About Project")

    st.info("""
This application predicts whether a patient is likely to have Diabetes using Machine Learning.

### Technologies

• Python

• Streamlit

• Pandas

• Scikit-Learn

• Random Forest
""")

    st.success("✅ Model Loaded Successfully")

# ---------------- HEADER ----------------

st.markdown("""
<div class="header">

<div class="title">
🩺 Diabetes Prediction Dashboard
</div>

<div class="subtitle">
Machine Learning Based Health Prediction System
</div>

</div>
""", unsafe_allow_html=True)

st.write("")

# ---------------- TOP METRICS ----------------

c1,c2,c3,c4=st.columns(4)

with c1:
    st.metric("Model","Random Forest")

with c2:
    st.metric("Inputs","8")

with c3:
    st.metric("Prediction","Binary")

with c4:
    st.metric("Status","Ready")
    # ---------------- PATIENT INFORMATION ----------------

st.write("")
st.markdown("## 📋 Patient Information")

col1, col2 = st.columns(2)

with col1:

    st.markdown("### 👤 Personal Details")

    gender = st.selectbox(
        "Gender",
        ["Male", "Female", "Other"]
    )

    age = st.slider(
        "Age",
        min_value=1,
        max_value=120,
        value=25
    )

    hypertension = st.radio(
        "Hypertension",
        [0, 1],
        horizontal=True
    )

    heart_disease = st.radio(
        "Heart Disease",
        [0, 1],
        horizontal=True
    )

with col2:

    st.markdown("### 🩺 Medical Details")

    smoking_history = st.selectbox(
        "Smoking History",
        [
            "never",
            "former",
            "current",
            "ever",
            "not current"
        ]
    )

    bmi = st.number_input(
        "BMI",
        min_value=0.0,
        max_value=60.0,
        value=25.0,
        step=0.1
    )

    hba1c = st.number_input(
        "HbA1c Level",
        min_value=3.0,
        max_value=15.0,
        value=5.5,
        step=0.1
    )

    glucose = st.number_input(
        "Blood Glucose Level",
        min_value=50,
        max_value=400,
        value=100,
        step=1
    )

st.write("")

# ---------------- CURRENT VALUES ----------------

st.markdown("## 📊 Current Patient Values")

m1, m2, m3, m4 = st.columns(4)

with m1:
    st.metric("👤 Age", age)

with m2:
    st.metric("⚖️ BMI", f"{bmi:.1f}")

with m3:
    st.metric("🩸 HbA1c", f"{hba1c:.1f}")

with m4:
    st.metric("🧪 Glucose", glucose)

st.write("")
st.markdown("---")
# ---------------- PREDICT BUTTON ----------------

if st.button("🩺 Predict Diabetes", use_container_width=True):

    # Create Input DataFrame
    myinput = pd.DataFrame(
        [[
            gender,
            age,
            hypertension,
            heart_disease,
            smoking_history,
            bmi,
            hba1c,
            glucose
        ]],
        columns=[
            "gender",
            "age",
            "hypertension",
            "heart_disease",
            "smoking_history",
            "bmi",
            "HbA1c_level",
            "blood_glucose_level"
        ]
    )

    # One Hot Encoding
    myinput = pd.get_dummies(
        myinput,
        columns=["gender", "smoking_history"],
        drop_first=True
    )

    # Match training columns
    myinput = myinput.reindex(
        columns=columns,
        fill_value=0
    )

    # Prediction
    prediction = model.predict(myinput)[0]

    st.markdown("---")
    st.subheader("📋 Prediction Result")

    if prediction == 1:

        st.markdown("""
        <div style="
        background:#FFE6E6;
        border-left:8px solid #DC3545;
        padding:25px;
        border-radius:15px;
        box-shadow:0px 4px 10px rgba(0,0,0,0.1);
        ">
        <h2 style="color:#DC3545;">⚠️ You have Diabetes</h2>
        <p style="font-size:18px;">
    
        Please consult a healthcare professional.
        </p>
        </div>
        """, unsafe_allow_html=True)

        
    else:

        st.markdown("""
        <div style="
        background:#E8FFF0;
        border-left:8px solid #28A745;
        padding:25px;
        border-radius:15px;
        box-shadow:0px 4px 10px rgba(0,0,0,0.1);
        ">
        <h2 style="color:#28A745;">✅ You Don't have Diabetes </h2>
        <p style="font-size:18px;">
    
        Good!! Keep maintaining a healthy lifestyle.
        </p>
        </div>
        """, unsafe_allow_html=True)

        

        # ---------------- HEALTH TIPS ----------------

st.write("")
st.markdown("---")
st.markdown("## 💡 Health Recommendations")

col1, col2 = st.columns(2)

with col1:
    st.success("""
### 🥗 Healthy Diet

✅ Eat more fruits and vegetables

✅ Choose whole grains

✅ Reduce sugar intake

✅ Drink plenty of water

✅ Avoid junk food
""")

with col2:
    st.info("""
### 🏃 Healthy Lifestyle

🚶 Exercise 30–45 minutes daily

😴 Sleep 7–9 hours

🚭 Avoid smoking

🩺 Regular health checkups

😊 Reduce stress
""")

# ---------------- ABOUT DASHBOARD ----------------

st.write("")
st.markdown("---")

st.markdown("""
<div style="
background:#D7F3FF;
padding:25px;
border-radius:18px;
box-shadow:0px 4px 10px rgba(0,0,0,0.1);
">

<h2 style="color:#1565C0;">
📘 About This Dashboard
</h2>

<p style="font-size:18px;color:#333;">
This dashboard predicts the likelihood of diabetes using a trained Machine Learning model.
It is designed to help understand how different health parameters influence diabetes prediction.
</p>

</div>
""", unsafe_allow_html=True)

# ---------------- FOOTER ----------------

st.write("")
st.markdown("---")

st.markdown("""
<div style="
background:linear-gradient(90deg,#1565C0,#1E88E5);
padding:25px;
border-radius:18px;
text-align:center;
color:white;
">

<h2>🩺 Diabetes Prediction Dashboard</h2>

<p style="font-size:18px;">
Developed using <b>Python • Streamlit • Pandas • Scikit-Learn</b>
</p>

<p>
❤️ Made with Streamlit for Machine Learning Project
</p>

</div>
""", unsafe_allow_html=True)

st.write("")

# ---------------- SIDEBAR FOOTER ----------------

with st.sidebar:
    st.markdown("---")
    st.caption("Version 1.0")
    st.caption("Made with ❤️ using Streamlit")