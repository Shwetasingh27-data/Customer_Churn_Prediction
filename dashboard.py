
import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Customer Churn Analytics",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# 2. LOAD DATASET
# ==========================================

@st.cache_data
def load_dataset():
    return pd.read_csv(
        "data/processed/cleaned_customer_churn.csv"
    )


df = load_dataset()

df["Churn"] = df["Churn"].astype(str).str.strip()

for col in ["tenure", "MonthlyCharges", "TotalCharges"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")


# ==========================================
# 3. BLACK GRADIENT THEME
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #080808,
        #11101C,
        #080808
    );
    color: #FFFFFF;
}

.block-container {
    padding-top: 2.5rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #171020,
        #080808
    );
    border-right: 1px solid #38284F;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #F5F3FF !important;
}

/* Main Title */

.main-title {
    font-size: 38px;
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
    color: #C4C4D0;
    font-size: 15px;
    margin-top: 8px;
    margin-bottom: 25px;
}

/* Section Heading */

.section-heading {
    color: #E9D5FF;
    font-size: 22px;
    font-weight: 750;
    margin-top: 18px;
    margin-bottom: 18px;
}

/* KPI Cards */

.kpi-card {
    padding: 23px;
    border-radius: 16px;
    min-height: 145px;
    border: 1px solid rgba(255,255,255,0.14);
    box-shadow: 0 8px 25px rgba(0,0,0,0.35);
}

.kpi-purple {
    background: linear-gradient(135deg, #49206F, #191126);
}

.kpi-blue {
    background: linear-gradient(135deg, #164B83, #10182D);
}

.kpi-gold {
    background: linear-gradient(135deg, #74501C, #24180D);
}

.kpi-green {
    background: linear-gradient(135deg, #17634E, #10251D);
}

.kpi-label {
    color: #FFFFFF !important;
    font-size: 15px;
    font-weight: 600;
}

.kpi-value {
    color: #FFFFFF !important;
    font-size: 31px;
    font-weight: 800;
    margin-top: 17px;
}

/* Dividers */

hr {
    border-color: #393047 !important;
}

/* Dataframe */

[data-testid="stDataFrame"] {
    border: 1px solid #40334F;
    border-radius: 12px;
}

/* Multiselect Tags */

[data-baseweb="tag"] {
    background-color: #6941A5 !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 4. HEADER
# ==========================================

st.markdown(
    '<div class="main-title">CUSTOMER CHURN ANALYTICS</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Business Intelligence Dashboard | '
    'Customer Retention & Churn Analysis'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# 5. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("🎛️ Dashboard Filters")
st.sidebar.caption("Customize your analysis")

filtered_df = df.copy()

# Contract Filter

if "Contract" in df.columns:

    contract_options = sorted(
        df["Contract"].dropna().unique().tolist()
    )

    selected_contract = st.sidebar.multiselect(
        "Contract Type",
        contract_options,
        default=contract_options
    )

    filtered_df = filtered_df[
        filtered_df["Contract"].isin(selected_contract)
    ]


# Internet Service Filter

if "InternetService" in df.columns:

    internet_options = sorted(
        df["InternetService"].dropna().unique().tolist()
    )

    selected_internet = st.sidebar.multiselect(
        "Internet Service",
        internet_options,
        default=internet_options
    )

    filtered_df = filtered_df[
        filtered_df["InternetService"].isin(selected_internet)
    ]


st.sidebar.divider()

# FIXED: Sidebar HTML using st.html

with st.sidebar:
    st.html("""
    <div style="
        background: linear-gradient(135deg, #49206F, #102E59);
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #7652A5;
        color: #FFFFFF;
        font-size: 14px;
        line-height: 1.6;
    ">
        <b>💡 Analysis Tip</b>
        <br><br>
        Use these filters to explore customer churn patterns
        and identify important customer segments.
    </div>
    """)


if filtered_df.empty:

    st.warning(
        "No customers found. Please change your filters."
    )

    st.stop()


# ==========================================
# 6. KPI CALCULATIONS
# ==========================================

total_customers = len(filtered_df)

churned_customers = (
    filtered_df["Churn"] == "Yes"
).sum()

retained_customers = (
    filtered_df["Churn"] == "No"
).sum()

churn_rate = (
    churned_customers / total_customers * 100
    if total_customers > 0 else 0
)

retention_rate = (
    retained_customers / total_customers * 100
    if total_customers > 0 else 0
)

avg_monthly_charges = (
    filtered_df["MonthlyCharges"].mean()
    if "MonthlyCharges" in filtered_df.columns
    else None
)


# ==========================================
# 7. KPI CARD FUNCTION
# ==========================================

def show_kpi(label, value, color_class):

    st.markdown(
        f"""
        <div class="kpi-card {color_class}">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# 8. BUSINESS OVERVIEW
# ==========================================

st.markdown(
    '<div class="section-heading">📌 Business Overview</div>',
    unsafe_allow_html=True
)

k1, k2, k3, k4 = st.columns(4)

with k1:
    show_kpi(
        "👥 Total Customers",
        f"{total_customers:,}",
        "kpi-purple"
    )

with k2:
    show_kpi(
        "🚨 Churned Customers",
        f"{churned_customers:,}",
        "kpi-gold"
    )

with k3:
    show_kpi(
        "📉 Churn Rate",
        f"{churn_rate:.2f}%",
        "kpi-blue"
    )

with k4:
    show_kpi(
        "💚 Retention Rate",
        f"{retention_rate:.2f}%",
        "kpi-green"
    )


# Second Row KPI Cards

st.markdown("")

k5, k6 = st.columns(2)

with k5:

    charges_value = (
        f"${avg_monthly_charges:.2f}"
        if pd.notna(avg_monthly_charges)
        else "N/A"
    )

    show_kpi(
        "💰 Average Monthly Charges",
        charges_value,
        "kpi-gold"
    )

with k6:

    show_kpi(
        "💚 Retained Customers",
        f"{retained_customers:,}",
        "kpi-green"
    )


# ==========================================
# 9. PLOTLY CHART THEME
# ==========================================

def style_chart(fig, height=370):

    fig.update_layout(
        template="plotly_dark",
        height=height,

        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",

        font=dict(
            family="Arial",
            color="#F4F4F5",
            size=12
        ),

        title_font=dict(
            size=18,
            color="#E9D5FF"
        ),

        margin=dict(
            l=25,
            r=25,
            t=65,
            b=35
        ),

        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#FFFFFF")
        ),

        xaxis=dict(
            gridcolor="#292333"
        ),

        yaxis=dict(
            gridcolor="#292333"
        )
    )

    return fig


# ==========================================
# 10. CHURN DISTRIBUTION
# ==========================================

st.divider()

st.markdown(
    '<div class="section-heading">'
    '📊 Customer Churn Distribution'
    '</div>',
    unsafe_allow_html=True
)

chart1, chart2 = st.columns(2)


# Donut Chart

with chart1:

    churn_distribution = (
        filtered_df["Churn"]
        .value_counts()
        .rename_axis("Customer Status")
        .reset_index(name="Customers")
    )

    fig = px.pie(
        churn_distribution,
        names="Customer Status",
        values="Customers",
        hole=0.65,

        color="Customer Status",

        color_discrete_map={
            "Yes": "#F59E0B",
            "No": "#8B5CF6"
        },

        title="Churn vs Retained Customers"
    )

    fig.update_traces(
        textinfo="percent+label",
        marker=dict(
            line=dict(
                color="#090909",
                width=3
            )
        )
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )


# Contract-wise Churn

with chart2:

    if "Contract" in filtered_df.columns:

        contract_churn = (
            filtered_df.groupby("Contract")
            .agg(
                total_customers=("Churn", "size"),

                churned_customers=(
                    "Churn",
                    lambda x: (x == "Yes").sum()
                )
            )
            .reset_index()
        )

        contract_churn["Churn Rate"] = (
            contract_churn["churned_customers"]
            / contract_churn["total_customers"] * 100
        )

        fig = px.bar(
            contract_churn,
            x="Contract",
            y="Churn Rate",
            color="Churn Rate",

            color_continuous_scale=[
                "#312E81",
                "#8B5CF6",
                "#F59E0B"
            ],

            text_auto=".2f",
            title="Contract-wise Churn Rate"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# ==========================================
# 11. PAYMENT METHOD ANALYSIS
# ==========================================

st.divider()

st.markdown(
    '<div class="section-heading">'
    '💳 Payment Method Analysis'
    '</div>',
    unsafe_allow_html=True
)

if "PaymentMethod" in filtered_df.columns:

    payment_data = (
        filtered_df.groupby("PaymentMethod")
        .agg(
            total_customers=("Churn", "size"),

            churned_customers=(
                "Churn",
                lambda x: (x == "Yes").sum()
            )
        )
        .reset_index()
    )

    payment_data["Churn Rate"] = (
        payment_data["churned_customers"]
        / payment_data["total_customers"] * 100
    )

    fig = px.bar(
        payment_data,
        x="PaymentMethod",
        y="Churn Rate",
        color="Churn Rate",

        color_continuous_scale=[
            "#312E81",
            "#8B5CF6",
            "#FBBF24"
        ],

        text_auto=".2f",
        title="Churn Rate by Payment Method"
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )


# ==========================================
# 12. TENURE ANALYSIS
# ==========================================

st.divider()

st.markdown(
    '<div class="section-heading">'
    '⏳ Customer Tenure Analysis'
    '</div>',
    unsafe_allow_html=True
)

if "tenure" in filtered_df.columns:

    tenure_df = filtered_df.copy()

    tenure_df["Tenure Group"] = pd.cut(
        tenure_df["tenure"],

        bins=[-1, 12, 24, 36, 48, 60, 72],

        labels=[
            "0-12 Months",
            "13-24 Months",
            "25-36 Months",
            "37-48 Months",
            "49-60 Months",
            "61-72 Months"
        ]
    )

    tenure_analysis = (
        tenure_df.groupby(
            "Tenure Group",
            observed=False
        )
        .agg(
            total_customers=("Churn", "size"),

            churned_customers=(
                "Churn",
                lambda x: (x == "Yes").sum()
            )
        )
        .reset_index()
    )

    tenure_analysis["Churn Rate"] = (
        tenure_analysis["churned_customers"]
        / tenure_analysis["total_customers"].replace(
            0, float("nan")
        )
        * 100
    )

    fig = px.area(
        tenure_analysis,
        x="Tenure Group",
        y="Churn Rate",

        markers=True,

        color_discrete_sequence=["#A78BFA"],

        title="Churn Rate Across Customer Tenure"
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )


# ==========================================
# 13. INTERNET SERVICE ANALYSIS
# ==========================================

st.divider()

st.markdown(
    '<div class="section-heading">'
    '🌐 Internet Service Analysis'
    '</div>',
    unsafe_allow_html=True
)

if "InternetService" in filtered_df.columns:

    internet_data = (
        filtered_df.groupby("InternetService")
        .agg(
            total_customers=("Churn", "size"),

            churned_customers=(
                "Churn",
                lambda x: (x == "Yes").sum()
            )
        )
        .reset_index()
    )

    internet_data["Churn Rate"] = (
        internet_data["churned_customers"]
        / internet_data["total_customers"] * 100
    )

    fig = px.bar(
        internet_data,
        x="InternetService",
        y="Churn Rate",
        color="Churn Rate",

        color_continuous_scale=[
            "#1D4ED8",
            "#8B5CF6",
            "#EC4899"
        ],

        text_auto=".2f",
        title="Internet Service-wise Churn Rate"
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )


# ==========================================
# 14. MONTHLY CHARGES ANALYSIS
# ==========================================

st.divider()

st.markdown(
    '<div class="section-heading">'
    '💰 Monthly Charges Analysis'
    '</div>',
    unsafe_allow_html=True
)

if "MonthlyCharges" in filtered_df.columns:

    fig = px.histogram(
        filtered_df,
        x="MonthlyCharges",

        color="Churn",

        nbins=30,
        barmode="overlay",
        opacity=0.75,

        color_discrete_map={
            "Yes": "#F59E0B",
            "No": "#8B5CF6"
        },

        title="Monthly Charges Distribution by Churn Status"
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )


# ==========================================
# 15. DATASET PREVIEW
# ==========================================

st.divider()

st.markdown(
    '<div class="section-heading">'
    '📁 Customer Dataset Preview'
    '</div>',
    unsafe_allow_html=True
)

st.caption(
    f"Showing {min(10, len(filtered_df))} records "
    f"from {len(filtered_df):,} filtered customers."
)

st.dataframe(
    filtered_df.head(10),
    use_container_width=True,
    hide_index=True
)


# ==========================================
# 16. PROFESSIONAL FOOTER - FIXED
# ==========================================

st.divider()

# FIX: Use st.html instead of st.markdown
# This prevents HTML from appearing as plain text.

st.html("""
<div style="
    text-align: center;
    color: #FFFFFF;
    padding: 28px;
    background: linear-gradient(
        90deg,
        #25143B,
        #101D35,
        #25143B
    );
    border-radius: 16px;
    border: 1px solid #7652A5;
">

    <div style="
        font-size: 21px;
        font-weight: 800;
        color: #D8B4FE;
    ">
        CUSTOMER CHURN ANALYTICS
    </div>

    <p style="
        margin-top: 12px;
        color: #FFFFFF;
        font-size: 14px;
    ">
        Machine Learning | Python | Streamlit | MySQL | Data Analytics
    </p>

    <p style="
        font-size: 12px;
        color: #C4C4D0;
        margin-bottom: 0;
    ">
        Customer Retention & Business Intelligence Dashboard
    </p>

</div>
""")
