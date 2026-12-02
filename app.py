import streamlit as st

st.set_page_config(
    page_title="HelpDesk AI",
    page_icon="🛠️",
    layout="wide"
)

# -----------------------
# Professional Theme
# -----------------------
st.markdown("""
<style>

/* Main background */
.stApp{
    background: linear-gradient(180deg,#f4f8fc,#eef4fb);
}

/* Main title */
.main-title{
    font-size:48px;
    font-weight:800;
    color:#0B5ED7;
    text-align:center;
    margin-bottom:5px;
}

/* Subtitle */
.subtitle{
    text-align:center;
    color:#4B5563;
    font-size:18px;
    margin-bottom:30px;
}

/* Cards */
.card{
    background:white;
    padding:25px;
    border-radius:15px;
    border:1px solid #DDE6F3;
    box-shadow:0px 4px 14px rgba(0,0,0,.08);
    margin-bottom:20px;
}

/* Prediction */
.prediction{
    background:#E8F4FF;
    border-left:8px solid #0B5ED7;
    padding:20px;
    border-radius:12px;
    font-size:28px;
    font-weight:bold;
    color:#0B5ED7;
}

/* Footer */
.footer{
    color:#666666;
    font-size:14px;
}

/* Buttons */
.stButton>button{
    width:100%;
    background:#0B5ED7;
    color:white;
    border:none;
    border-radius:10px;
    padding:12px;
    font-size:18px;
    font-weight:600;
}

.stButton>button:hover{
    background:#084298;
    color:white;
}

/* Text Area */
textarea{
    font-size:18px !important;
}

</style>
""", unsafe_allow_html=True)

# -----------------------
# Header
# -----------------------

st.markdown('<div class="main-title">🛠️ HelpDesk AI</div>', unsafe_allow_html=True)

st.markdown(
"""
<div class="subtitle">
Classroom prototype that uses Machine Learning to classify fictional help desk requests
into Technology, Billing, or Account Access.
</div>
""",
unsafe_allow_html=True)

# -----------------------
# Layout
# -----------------------

left, right = st.columns([2,1])

with left:

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("Enter a Support Request")

    request = st.text_area(
        "",
        height=220,
        placeholder="Example: My laptop freezes every time I open Excel."
    )

    classify = st.button("Classify Request")

    if classify:

        if request.strip() == "":
            st.warning("Please enter a support request.")

        else:

            # Replace this with your trained model prediction
            prediction = "Technology"

            st.markdown(
                f"""
                <div class="prediction">
                Predicted Category:<br>
                {prediction}
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown("</div>", unsafe_allow_html=True)

with right:

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("📊 Dataset")

    st.metric("Technology",30)
    st.metric("Billing",30)
    st.metric("Account Access",30)

    st.markdown("---")

    st.metric("Test Accuracy","95%")
    st.metric("Test Examples","18")

    st.caption(
        "Accuracy measures performance on fictional test data, "
        "not confidence in an individual prediction."
    )

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("💡 Example Requests")

    st.markdown("""
**Technology**

My laptop keeps crashing after startup.

**Billing**

I was charged twice for the same invoice.

**Account Access**

I forgot my password and cannot sign in.
""")

    st.markdown("</div>", unsafe_allow_html=True)

# -----------------------
# Bottom Section
# -----------------------

st.markdown('<div class="card">', unsafe_allow_html=True)

st.subheader("How It Works")

st.markdown("""
1. Loads the fictional support ticket dataset.
2. Checks the dataset for errors.
3. Splits the data into training and testing sets.
4. Uses TF-IDF to convert text into numbers.
5. Uses Logistic Regression to predict the support category.
""")

st.markdown("</div>", unsafe_allow_html=True)

st.info(
    "Classroom prototype trained on fictional examples. Predictions may be incorrect. "
    "Unrelated requests may still receive a category."
)

st.markdown(
"""
<div class="footer">
User requests are processed only within this app.
They are not saved or sent to external services.
</div>
""",
unsafe_allow_html=True)