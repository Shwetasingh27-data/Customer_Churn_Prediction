
import streamlit as st
import pandas as pd
import joblib
import uuid

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# 2. BLACK + PURPLE THEME
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #080810,
        #11101F,
        #090912
    ) !important;
    color: #F3E8FF !important;
    color-scheme: dark;
}

[data-testid="stAppViewContainer"],
[data-testid="stHeader"] {
    background: #090912 !important;
}

.block-container {
    padding-top: 2.5rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

.main-title {
    font-size: 40px;
    font-weight: 800;
    background: linear-gradient(
        90deg,
        #C084FC,
        #60A5FA,
        #FBBF24
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle {
    color: #C4C4D0 !important;
    font-size: 16px;
    margin: 10px 0 25px 0;
}

h1, h2, h3 {
    color: #E9D5FF !important;
}

/* FORM */

[data-testid="stForm"] {
    background: linear-gradient(
        135deg,
        #171020,
        #10182D
    ) !important;
    padding: 25px !important;
    border: 1px solid #49345D !important;
    border-radius: 16px !important;
}

/* LABELS */

[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p {
    color: #E9D5FF !important;
    font-weight: 600 !important;
}

/* INPUT FIELDS */

.stApp input,
.stApp textarea {
    background-color: #302342 !important;
    color: #F3E8FF !important;
    -webkit-text-fill-color: #F3E8FF !important;
    border: 1px solid #A855F7 !important;
    border-radius: 10px !important;
    caret-color: #FFFFFF !important;
}

/* SELECTBOX */

.stApp [data-baseweb="select"] > div {
    background-color: #302342 !important;
    color: #F3E8FF !important;
    border: 1px solid #7652A5 !important;
    border-radius: 10px !important;
}

.stApp [data-baseweb="select"] span {
    color: #F3E8FF !important;
    -webkit-text-fill-color: #F3E8FF !important;
}

.stApp [data-baseweb="select"] svg {
    fill: #D8B4FE !important;
    color: #D8B4FE !important;
}

/* NUMBER INPUT BUTTONS */

.stApp [data-testid="stNumberInput"] button {
    background-color: #49306B !important;
    color: #FFFFFF !important;
    border: 1px solid #7652A5 !important;
}

/* DROPDOWN OPTIONS */

[data-baseweb="popover"],
[data-baseweb="popover"] ul,
[data-baseweb="menu"] {
    background-color: #211832 !important;
    color: #F3E8FF !important;
    border: 1px solid #7652A5 !important;
}

[data-baseweb="popover"] li,
[data-baseweb="popover"] [role="option"] {
    background-color: #211832 !important;
    color: #F3E8FF !important;
}

[data-baseweb="popover"] li:hover,
[data-baseweb="popover"] [role="option"]:hover {
    background-color: #49306B !important;
    color: #FFFFFF !important;
}

/* PLACEHOLDER */

.stApp input::placeholder,
.stApp textarea::placeholder {
    color: #B8A7CC !important;
    -webkit-text-fill-color: #B8A7CC !important;
    opacity: 1 !important;
}

/* BUTTONS */

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(
        90deg,
        #7041A6,
        #2563A6
    ) !important;
    color: #FFFFFF !important;
    border: 1px solid #9870CE !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    border-color: #D8B4FE !important;
    box-shadow: 0 0 12px rgba(139, 92, 246, 0.4);
}

/* METRIC CARDS */

[data-testid="stMetric"] {
    background: linear-gradient(
        135deg,
        #25143B,
        #101D35
    ) !important;
    border: 1px solid #49345D !important;
    border-radius: 14px !important;
    padding: 20px !important;
}

[data-testid="stMetricLabel"] {
    color: #D8B4FE !important;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-weight: 800 !important;
}

/* PROGRESS BAR */

[data-testid="stProgressBar"] > div {
    background: #241936 !important;
}

[data-testid="stProgressBar"] > div > div {
    background: linear-gradient(
        90deg,
        #8B5CF6,
        #60A5FA,
        #FBBF24
    ) !important;
}

/* ALERTS AND DIVIDERS */

[data-testid="stAlert"] {
    border-radius: 12px !important;
}

hr {
    border-color: #49345D !important;
}

/* FOOTER */

.footer {
    text-align: center;
    padding: 25px;
    background: linear-gradient(
        90deg,
        #25143B,
        #101D35,
        #25143B
    );
    border: 1px solid #7652A5;
    border-radius: 16px;
    color: #C4C4D0;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. LOAD MODEL AND DATASET
# ==========================================

@st.cache_resource
def load_model():
    return joblib.load("best_churn_model.pkl")


@st.cache_data
def load_dataset():
    return pd.read_csv(
        "data/processed/cleaned_customer_churn.csv"
    )


model = load_model()

threshold = float(
    joblib.load("best_threshold.pkl")
)

df = load_dataset()


# ==========================================
# 4. APPLICATION HEADER
# ==========================================

st.markdown(
    '<div class="main-title">'
    '📊 CUSTOMER CHURN PREDICTION SYSTEM'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Machine Learning | Customer Retention | Business Intelligence'
    '</div>',
    unsafe_allow_html=True
)

st.success("Machine Learning Model Loaded Successfully!")

st.divider()


# ==========================================
# 5. CUSTOMER INPUT FORM
# ==========================================

st.header("👤 Enter Customer Details")

input_df = df.drop(
    columns=["customerID", "Churn"],
    errors="ignore"
)

with st.form("customer_form"):

    customer_id_input = st.text_input(
        "Customer ID (Optional)",
        placeholder="Enter customer ID or leave blank"
    )

    customer_data = {}

    for col in input_df.columns:

        if not pd.api.types.is_numeric_dtype(input_df[col]):

            options = sorted(
                input_df[col].dropna().unique().tolist()
            )

            customer_data[col] = st.selectbox(
                col,
                options
            )

        else:

            median_value = float(
                input_df[col].median()
            )

            customer_data[col] = st.number_input(
                col,
                value=median_value
            )

    submitted = st.form_submit_button(
        "🔍 Predict Customer Churn",
        use_container_width=True
    )


# ==========================================
# 6. CUSTOMER CHURN PREDICTION
# ==========================================

if submitted:

    customer_id = customer_id_input.strip()

    if not customer_id:
        customer_id = (
            "AUTO-" + uuid.uuid4().hex[:10].upper()
        )

    new_customer_df = pd.DataFrame(
        [customer_data]
    )

    categorical_columns = new_customer_df.select_dtypes(
        include=["object"]
    ).columns

    encoded_customer = pd.get_dummies(
        new_customer_df,
        columns=categorical_columns,
        drop_first=True,
        dtype=int
    )

    encoded_customer = encoded_customer.reindex(
        columns=model.feature_names_in_,
        fill_value=0
    )

    probability = model.predict_proba(
        encoded_customer
    )[0][1]

    prediction_value = int(
        probability >= threshold
    )

    prediction_label = (
        "Churn" if prediction_value == 1 else "Stay"
    )

    # ======================================
    # 7. DISPLAY PREDICTION RESULT
    # ======================================

    st.divider()

    st.header("📈 Customer Prediction Result")

    st.write(
        f"**Customer ID:** {customer_id}"
    )

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Churn Probability",
            f"{probability * 100:.2f}%"
        )

    with col2:

        st.metric(
            "Prediction Threshold",
            f"{threshold * 100:.0f}%"
        )

    st.write("Customer Churn Risk Probability")

    st.progress(float(probability))

    if prediction_value == 1:

        st.error(
            "⚠️ HIGH RISK: Customer is likely to Churn!"
        )

        st.write(
            "Recommendation: Contact this customer "
            "and consider offering retention benefits."
        )

    else:

        st.success(
            "✅ LOW RISK: Customer is likely to Stay!"
        )

        st.write(
            "Recommendation: Continue providing "
            "quality customer service."
        )

    st.caption(
        "Prediction generated using the trained Machine Learning model."
    )


# ==========================================
# 8. FOOTER
# ==========================================

st.divider()

st.html("""
<div class="footer">

    <div style="
        font-size:21px;
        font-weight:800;
        color:#D8B4FE;
    ">
        CUSTOMER CHURN PREDICTION
    </div>

    <p style="color:#FFFFFF; margin-top:12px;">
        Machine Learning | Python | Streamlit
    </p>

    <p style="font-size:12px;">
        Customer Retention & Business Intelligence
    </p>

</div>
""")
