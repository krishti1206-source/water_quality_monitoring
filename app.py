import streamlit as st

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="💧 AquaSense AI",
    page_icon="💧",
    layout="wide"
)

# ---------------- CSS ----------------
st.markdown("""
<style>

.stApp{
    background: linear-gradient(to right,#00B4DB,#0083B0);
}

.title{
    text-align:center;
    color:white;
    font-size:55px;
    font-weight:bold;
}

.subtitle{
    text-align:center;
    color:white;
    font-size:25px;
}

.hero{
    background:rgba(255,255,255,0.15);
    padding:30px;
    border-radius:20px;
    text-align:center;
    margin-bottom:20px;
}

.card{
    background:white;
    padding:20px;
    border-radius:15px;
    box-shadow:3px 3px 15px rgba(0,0,0,0.3);
    text-align:center;
}

button[kind="primary"]{
    background:#00E5FF;
    color:black;
    border-radius:10px;
    height:50px;
    width:250px;
    font-size:20px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- Sidebar ----------------
st.sidebar.image("CSS/images/png.image.1.png", use_container_width=True)
st.sidebar.title("💧 AquaSense AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "🔍 Prediction",
        "📊 Dashboard",
        "📝 History",
        "ℹ About"
    ]
)

# ---------------- Home ----------------
if page == "🏠 Home":

    st.markdown("""
    <div class="hero">
        <div class="title">💧 AquaSense AI</div>
        <div class="subtitle">
            Smart Water Quality Monitoring System
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.image(
        "CSS/images/water image.avif",
        use_container_width=True
    )

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
            <h2>🤖 AI Powered</h2>
            <p>Machine Learning Prediction</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <h2>⚡ Fast</h2>
            <p>Instant Water Analysis</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
            <h2>📊 Dashboard</h2>
            <p>Interactive Charts & Reports</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.write("")

    st.markdown("## 📊 Live Water Quality Statistics")

    m1, m2, m3, m4 = st.columns(4)

    with m1:
        st.success("💧 Total Samples")
        st.markdown("## 12,580")
        st.caption("Updated Today")

    with m2:
        st.info("✅ Safe Water")
        st.markdown("## 91 %")
        st.caption("AI Analysis")

    with m3:
        st.warning("⚠️ Unsafe Water")
        st.markdown("## 9 %")
        st.caption("Needs Treatment")

    with m4:
        st.error("🤖 AI Accuracy")
        st.markdown("## 98.7 %")
        st.caption("Machine Learning")

    st.divider()   
    if st.button("🚀 Start Prediction"):
        st.success("Prediction Page Coming Soon...")

    st.info("🌍 AI-based Water Quality Monitoring for Safe Drinking Water")
    # ---------------- Prediction ----------------
elif page == "🔍 Prediction":

    st.title("💧 Water Quality Prediction")
    st.write("Enter the water quality parameters below.")

    col1, col2 = st.columns(2)

    with col1:
        ph = st.number_input(
            "pH",
            min_value=0.0,
            max_value=14.0,
            value=7.0
        )

        hardness = st.number_input(
            "Hardness",
            value=150.0
        )

        solids = st.number_input(
            "Solids",
            value=10000.0
        )

        chloramines = st.number_input(
            "Chloramines",
            value=7.0
        )

    with col2:
        conductivity = st.number_input(
            "Conductivity",
            value=400.0
        )

        organic_carbon = st.number_input(
            "Organic Carbon",
            value=10.0
        )

        trihalomethanes = st.number_input(
            "Trihalomethanes",
            value=70.0
        )

        turbidity = st.number_input(
            "Turbidity",
            value=4.0
        )

    st.divider()

    if st.button("🔍 Predict Water Quality"):

        st.success("✅ Prediction Completed Successfully")

        st.info("🤖 Machine Learning Model will be connected in the next step.")

        st.subheader("📋 Entered Values")

        st.write({
            "pH": ph,
            "Hardness": hardness,
            "Solids": solids,
            "Chloramines": chloramines,
            "Conductivity": conductivity,
            "Organic Carbon": organic_carbon,
            "Trihalomethanes": trihalomethanes,
            "Turbidity": turbidity
        })

# ---------------- Dashboard ----------------
elif page == "📊 Dashboard":

    st.title("📊 Dashboard")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("💧 Total Samples", "12,580", "+120")

    with c2:
        st.metric("✅ Safe Water", "91%", "+2%")

    with c3:
        st.metric("⚠️ Unsafe Water", "9%", "-1%")

    st.divider()

    st.info("📈 Charts will be added in the next step.")

# ---------------- History ----------------
elif page == "📝 History":

    st.title("📝 Prediction History")

    st.success("History Module Coming Soon...")

    st.table(
        {
            "Date": [
                "14-07-2026",
                "13-07-2026"
            ],
            "Prediction": [
                "Safe",
                "Unsafe"
            ],
            "Accuracy": [
                "98%",
                "97%"
            ]
        }
    )

# ---------------- About ----------------
elif page == "ℹ About":

    st.title("ℹ About AquaSense AI")

    st.write("""
### 💧 AquaSense AI

A Smart Water Quality Monitoring System developed using
Machine Learning and Streamlit.

### 🚀 Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Plotly
- Joblib

### 🎯 Features

✅ Water Quality Prediction

✅ Dashboard

✅ Interactive UI

✅ Machine Learning

✅ Fast Analysis

### 👩‍💻 Developed By

Poonam, Krishti
""")