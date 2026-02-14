import streamlit as st
import requests
from datetime import datetime

# ============================================================
# CONFIGURATION — Update this with your n8n webhook URL
# ============================================================
N8N_WEBHOOK_URL = "https://hilliard.app.n8n.cloud/webhook/real-estate-form"
# ============================================================

# --- Page Config ---
st.set_page_config(
    page_title="Hilliard Realty Group — Property Intake",
    page_icon="🏛️",
    layout="centered",
)

# --- Premium Custom Styling ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Montserrat:wght@300;400;500;600;700&display=swap');

    :root {
        --obsidian: #0d0d0d;
        --charcoal: #1a1a1a;
        --slate: #2c2c2c;
        --graphite: #3d3d3d;
        --silver: #8a8a8a;
        --pearl: #c0c0c6;
        --champagne: #b0b0b8;
        --ivory: #f0f0f2;
        --cream: #f5f5f7;
        --white: #ffffff;
        --gold: #b8953e;
        --gold-light: #d4af5e;
        --gold-muted: rgba(184,149,62,0.12);
        --success: #4a7c59;
        --error: #8b3a3a;
    }

    /* === Global Reset === */
    .stApp {
        background: var(--cream) !important;
    }

    .main .block-container {
        max-width: 780px;
        padding: 0 1.5rem 4rem;
    }

    /* Hide Streamlit branding */
    #MainMenu, footer, header { visibility: hidden; }

    /* === Hero Header === */
    .hero-wrapper {
        background: linear-gradient(165deg, var(--obsidian) 0%, var(--charcoal) 40%, var(--slate) 100%);
        margin: -6rem -6rem 0;
        padding: 3.5rem 3rem 3rem;
        position: relative;
        overflow: hidden;
        border-radius: 0 0 32px 32px;
        margin-bottom: 2.5rem;
    }

    .hero-wrapper::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0; bottom: 0;
        background:
            repeating-linear-gradient(
                90deg,
                transparent,
                transparent 80px,
                rgba(184,149,62,0.03) 80px,
                rgba(184,149,62,0.03) 81px
            ),
            repeating-linear-gradient(
                0deg,
                transparent,
                transparent 80px,
                rgba(184,149,62,0.03) 80px,
                rgba(184,149,62,0.03) 81px
            );
    }

    .hero-wrapper::after {
        content: '';
        position: absolute;
        top: -50%; right: -20%;
        width: 500px; height: 500px;
        background: radial-gradient(circle, rgba(184,149,62,0.08) 0%, transparent 70%);
        border-radius: 50%;
    }

    .hero-content { position: relative; z-index: 1; }

    .brand-mark {
        display: flex;
        align-items: center;
        gap: 14px;
        margin-bottom: 1.75rem;
    }

    .brand-logo {
        width: 48px; height: 48px;
        border: 1.5px solid var(--gold);
        border-radius: 4px;
        display: flex; align-items: center; justify-content: center;
        position: relative;
    }

    .brand-logo::after {
        content: '⟐';
        color: var(--gold);
        font-size: 1.5rem;
    }

    .brand-name {
        font-family: 'Montserrat', sans-serif;
        font-weight: 600;
        font-size: 0.75rem;
        letter-spacing: 0.35em;
        text-transform: uppercase;
        color: var(--pearl);
    }

    .hero-title {
        font-family: 'Playfair Display', serif;
        font-size: 2.4rem;
        font-weight: 500;
        color: var(--white);
        line-height: 1.2;
        margin-bottom: 0.75rem;
        letter-spacing: -0.01em;
    }

    .hero-title em {
        color: var(--champagne);
        font-style: italic;
    }

    .hero-subtitle {
        font-family: 'Montserrat', sans-serif;
        font-size: 0.85rem;
        font-weight: 400;
        color: var(--silver);
        letter-spacing: 0.04em;
        line-height: 1.7;
    }

    .gold-line {
        width: 48px; height: 1.5px;
        background: linear-gradient(90deg, var(--gold), var(--gold-light));
        margin: 1.25rem 0;
    }

    /* === Form Card === */
    div[data-testid="stForm"] {
        background: var(--white);
        border-radius: 24px;
        padding: 2.5rem 2.5rem 2rem;
        box-shadow:
            0 1px 2px rgba(0,0,0,0.04),
            0 4px 16px rgba(0,0,0,0.04),
            0 12px 48px rgba(0,0,0,0.03);
        border: 1px solid rgba(0,0,0,0.04);
    }

    /* === Section Headers === */
    .form-section {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 0.25rem;
        padding-top: 0.25rem;
    }

    .form-section-line {
        height: 1px;
        background: linear-gradient(90deg, var(--champagne), transparent);
        flex-grow: 1;
    }

    .form-section-num {
        font-family: 'Montserrat', sans-serif;
        font-size: 0.65rem;
        font-weight: 600;
        letter-spacing: 0.15em;
        color: var(--gold);
        background: var(--gold-muted);
        padding: 4px 10px;
        border-radius: 4px;
        flex-shrink: 0;
    }

    .form-section-title {
        font-family: 'Playfair Display', serif;
        font-size: 1.1rem;
        font-weight: 500;
        color: var(--charcoal);
        flex-shrink: 0;
    }

    .section-desc {
        font-family: 'Montserrat', sans-serif;
        font-size: 0.78rem;
        color: var(--silver);
        margin-bottom: 1rem;
        letter-spacing: 0.01em;
    }

    /* === Form Inputs === */
    .stTextInput > label,
    .stNumberInput > label,
    .stTextArea > label,
    .stSelectbox > label {
        font-family: 'Montserrat', sans-serif !important;
        font-size: 0.72rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.1em !important;
        text-transform: uppercase !important;
        color: var(--graphite) !important;
    }

    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stTextArea > div > div > textarea {
        background-color: var(--cream) !important;
        border: 1px solid #d8d8dc !important;
        border-radius: 8px !important;
        font-family: 'Cormorant Garamond', serif !important;
        font-size: 1.05rem !important;
        color: var(--charcoal) !important;
        padding: 12px 16px !important;
        transition: all 0.3s ease !important;
    }

    .stSelectbox > div > div {
        border: 1px solid #d8d8dc !important;
        border-radius: 8px !important;
        font-family: 'Cormorant Garamond', serif !important;
        font-size: 1.05rem !important;
        transition: all 0.3s ease !important;
    }

    .stTextInput > div > div > input:focus,
    .stNumberInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: var(--gold) !important;
        background: var(--white) !important;
        box-shadow: 0 0 0 3px var(--gold-muted) !important;
    }

    .stTextInput > div > div > input::placeholder,
    .stTextArea > div > div > textarea::placeholder {
        color: #aaaaae !important;
        font-style: italic !important;
    }

    .stTextArea > div > div > textarea {
        min-height: 130px !important;
        line-height: 1.7 !important;
    }

    .stSelectbox > div > div {
        cursor: pointer !important;
        border: 1px solid #d8d8dc !important;
        border-radius: 8px !important;
    }

    /* Dropdown menu */
    [data-baseweb="menu"] {
        background: var(--white) !important;
    }

    [data-baseweb="menu"] li {
        color: #1a1a1a !important;
    }

    [data-baseweb="menu"] li:hover {
        background: #e8e8ec !important;
    }

    /* === Radio Buttons === */
    .stRadio > div {
        flex-direction: row !important;
        gap: 12px !important;
    }

    .stRadio > label {
        font-family: 'Montserrat', sans-serif !important;
        font-size: 0.72rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.1em !important;
        text-transform: uppercase !important;
        color: var(--graphite) !important;
    }

    /* === Submit Button === */
    button[kind="formSubmit"] {
        background: linear-gradient(135deg, var(--charcoal), var(--obsidian)) !important;
        color: var(--pearl) !important;
        border: 1px solid var(--graphite) !important;
        border-radius: 8px !important;
        padding: 0.85rem 2.5rem !important;
        font-family: 'Montserrat', sans-serif !important;
        font-weight: 600 !important;
        font-size: 0.75rem !important;
        letter-spacing: 0.2em !important;
        text-transform: uppercase !important;
        width: 100% !important;
        transition: all 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94) !important;
        position: relative !important;
        overflow: hidden !important;
    }

    button[kind="formSubmit"]:hover {
        background: linear-gradient(135deg, var(--slate), var(--charcoal)) !important;
        color: var(--champagne) !important;
        border-color: var(--gold) !important;
        box-shadow: 0 4px 24px rgba(184,149,62,0.15), 0 0 0 1px var(--gold) !important;
        transform: translateY(-1px) !important;
    }

    button[kind="formSubmit"]:active {
        transform: translateY(0) !important;
    }

    /* === Divider === */
    .luxury-divider {
        display: flex;
        align-items: center;
        gap: 16px;
        margin: 2rem 0 1.5rem;
    }

    .luxury-divider .line {
        flex-grow: 1;
        height: 1px;
        background: linear-gradient(90deg, transparent, #d8d8dc, transparent);
    }

    .luxury-divider .diamond {
        color: var(--gold);
        font-size: 0.6rem;
        opacity: 0.6;
    }

    /* === Status Messages === */
    .success-card {
        background: linear-gradient(135deg, #f0f5f1, #e8f0ea);
        border: 1px solid #c8d8cb;
        border-radius: 16px;
        padding: 2rem;
        text-align: center;
        margin-top: 1.5rem;
        position: relative;
        overflow: hidden;
    }

    .success-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 3px;
        background: linear-gradient(90deg, var(--success), #6a9b73);
    }

    .success-card .icon {
        font-size: 2rem;
        margin-bottom: 0.5rem;
    }

    .success-card h3 {
        font-family: 'Playfair Display', serif !important;
        font-size: 1.25rem !important;
        color: var(--success) !important;
        margin-bottom: 0.5rem !important;
    }

    .success-card p {
        font-family: 'Montserrat', sans-serif;
        font-size: 0.85rem;
        color: #5a7d60;
        line-height: 1.6;
    }

    .error-card {
        background: linear-gradient(135deg, #f5efef, #f0e8e8);
        border: 1px solid #d8c8c8;
        border-radius: 16px;
        padding: 2rem;
        text-align: center;
        margin-top: 1.5rem;
        position: relative;
        overflow: hidden;
    }

    .error-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 3px;
        background: linear-gradient(90deg, var(--error), #a55050);
    }

    .error-card h3 {
        font-family: 'Playfair Display', serif !important;
        color: var(--error) !important;
    }

    .error-card p {
        font-family: 'Montserrat', sans-serif;
        font-size: 0.85rem;
        color: #8b5a5a;
    }

    /* === Footer === */
    .footer-bar {
        text-align: center;
        margin-top: 3rem;
        padding-top: 2rem;
        border-top: 1px solid #dcdce0;
    }

    .footer-bar p {
        font-family: 'Montserrat', sans-serif;
        font-size: 0.7rem;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        color: var(--silver);
    }

    .footer-bar .footer-gold {
        color: var(--gold);
    }

    /* === Responsive === */
    @media (max-width: 640px) {
        .hero-wrapper { padding: 2.5rem 1.5rem 2rem; }
        .hero-title { font-size: 1.8rem; }
        div[data-testid="stForm"] { padding: 1.5rem 1.25rem; }
    }
</style>
""", unsafe_allow_html=True)

# --- Hero Header ---
st.markdown("""
<div class="hero-wrapper">
    <div class="hero-content">
        <div class="brand-mark">
            <div class="brand-logo"></div>
            <div class="brand-name">Hilliard Realty Group</div>
        </div>
        <div class="hero-title">Property <em>Intake</em> Form</div>
        <div class="gold-line"></div>
        <div class="hero-subtitle">
            Provide your property details below. Our team will review your submission<br>
            and connect with you to discuss next steps.
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# --- Form ---
with st.form("real_estate_form", clear_on_submit=True):

    # --- Section 1: Transaction Type ---
    st.markdown("""
    <div class="form-section">
        <span class="form-section-num">01</span>
        <span class="form-section-title">Transaction Type</span>
        <div class="form-section-line"></div>
    </div>
    <p class="section-desc">Please indicate whether you are looking to buy or sell a property.</p>
    """, unsafe_allow_html=True)

    transaction_type = st.radio(
        "Transaction Type",
        options=["Selling a Property", "Buying a Property"],
        horizontal=True,
        label_visibility="collapsed",
    )

    # --- Section 2: Client Information ---
    st.markdown("""
    <div class="luxury-divider"><div class="line"></div><span class="diamond">◆</span><div class="line"></div></div>
    <div class="form-section">
        <span class="form-section-num">02</span>
        <span class="form-section-title">Client Information</span>
        <div class="form-section-line"></div>
    </div>
    <p class="section-desc">Your contact details for our records and correspondence.</p>
    """, unsafe_allow_html=True)

    full_name = st.text_input("Full Name *", placeholder="e.g. Jonathan Hilliard")
    col_email, col_phone = st.columns(2)
    with col_email:
        email = st.text_input("Email Address *", placeholder="e.g. jonathan@email.com")
    with col_phone:
        phone = st.text_input("Phone Number *", placeholder="e.g. (904) 555-0123")

    # --- Section 3: Property Details ---
    st.markdown("""
    <div class="luxury-divider"><div class="line"></div><span class="diamond">◆</span><div class="line"></div></div>
    <div class="form-section">
        <span class="form-section-num">03</span>
        <span class="form-section-title">Property Details</span>
        <div class="form-section-line"></div>
    </div>
    <p class="section-desc">Provide the key characteristics and location of the property.</p>
    """, unsafe_allow_html=True)

    property_address = st.text_input("Property Address *", placeholder="e.g. 742 Oceanview Drive, Jacksonville, FL 32250")

    property_type = st.selectbox(
        "Property Type *",
        options=["", "Single Family Home", "Condo / Townhouse", "Multi-Family", "Land / Lot", "Commercial", "Other"],
        format_func=lambda x: "Select property type..." if x == "" else x,
    )

    col_bed, col_bath = st.columns(2)
    with col_bed:
        bedrooms = st.number_input("Bedrooms *", min_value=0, max_value=50, value=0, step=1)
    with col_bath:
        bathrooms = st.number_input("Bathrooms *", min_value=0, max_value=50, value=0, step=1)

    col_sqft, col_year = st.columns(2)
    with col_sqft:
        sqft = st.number_input("Square Footage", min_value=0, value=0, step=100)
    with col_year:
        year_built = st.number_input("Year Built", min_value=1800, max_value=2030, value=2000, step=1)

    price = st.text_input("Listing / Desired Price ($) *", placeholder="e.g. $750,000")

    # --- Section 4: Property Description ---
    st.markdown("""
    <div class="luxury-divider"><div class="line"></div><span class="diamond">◆</span><div class="line"></div></div>
    <div class="form-section">
        <span class="form-section-num">04</span>
        <span class="form-section-title">Property Description</span>
        <div class="form-section-line"></div>
    </div>
    <p class="section-desc">Describe the property in detail — features, upgrades, neighborhood, and condition.</p>
    """, unsafe_allow_html=True)

    description = st.text_area(
        "Description *",
        placeholder="e.g. Stunning waterfront property with panoramic views, recently renovated kitchen with marble countertops, hardwood floors throughout, resort-style pool and spa, three-car garage...",
        height=150,
    )

    # --- Section 5: Additional Information ---
    st.markdown("""
    <div class="luxury-divider"><div class="line"></div><span class="diamond">◆</span><div class="line"></div></div>
    <div class="form-section">
        <span class="form-section-num">05</span>
        <span class="form-section-title">Additional Information</span>
        <div class="form-section-line"></div>
    </div>
    <p class="section-desc">Help us understand your timeline and any other relevant details.</p>
    """, unsafe_allow_html=True)

    timeline = st.selectbox(
        "Timeline *",
        options=["", "Immediately", "Within 1 month", "1-3 months", "3-6 months", "6+ months", "Just exploring"],
        format_func=lambda x: "Select your timeline..." if x == "" else x,
    )

    pre_approved = st.selectbox(
        "Pre-Approved for Mortgage? (Buyers Only)",
        options=["", "Yes", "No", "Not Applicable (Selling)"],
        format_func=lambda x: "Select an option..." if x == "" else x,
    )

    additional_notes = st.text_area(
        "Additional Notes",
        placeholder="e.g. Preferred neighborhoods, HOA considerations, special requirements, renovation plans...",
        height=100,
    )

    # --- Divider before submit ---
    st.markdown("""
    <div class="luxury-divider"><div class="line"></div><span class="diamond">◆</span><div class="line"></div></div>
    """, unsafe_allow_html=True)

    submitted = st.form_submit_button("Submit Property Details", use_container_width=True)

# --- Handle Submission ---
if submitted:
    missing = []
    if not full_name.strip():
        missing.append("Full Name")
    if not email.strip():
        missing.append("Email Address")
    if not phone.strip():
        missing.append("Phone Number")
    if not property_address.strip():
        missing.append("Property Address")
    if not property_type:
        missing.append("Property Type")
    if not price.strip():
        missing.append("Price")
    if not description.strip():
        missing.append("Property Description")
    if not timeline:
        missing.append("Timeline")

    if missing:
        st.markdown(f"""
        <div class="error-card">
            <div class="icon">⚠</div>
            <h3>Required Fields Missing</h3>
            <p>Please complete the following: {', '.join(missing)}</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        payload = {
            "Transaction Type": transaction_type,
            "Full Name": full_name.strip(),
            "Email Address": email.strip(),
            "Phone Number": phone.strip(),
            "Property Address": property_address.strip(),
            "Property Type": property_type,
            "Number of Bedrooms": str(bedrooms),
            "Number of Bathrooms": str(bathrooms),
            "Square Footage": str(sqft) if sqft > 0 else "",
            "Year Built": str(year_built),
            "Listing / Desired Price ($)": price.strip(),
            "Property Description": description.strip(),
            "Timeline": timeline,
            "Pre-Approved for Mortgage? (Buyers only)": pre_approved if pre_approved else "",
            "Additional Notes": additional_notes.strip(),
            "Date Submitted": datetime.now().strftime("%Y-%m-%d %H:%M"),
        }

        try:
            with st.spinner("Submitting your property details..."):
                response = requests.post(N8N_WEBHOOK_URL, json=payload, timeout=15)

            if response.ok:
                st.markdown("""
                <div class="success-card">
                    <div class="icon">✦</div>
                    <h3>Submission Received</h3>
                    <p>Thank you for your submission. A member of our team will review<br>
                    your property details and reach out within 24 hours.</p>
                </div>
                """, unsafe_allow_html=True)
                st.balloons()
            else:
                st.markdown(f"""
                <div class="error-card">
                    <div class="icon">✕</div>
                    <h3>Submission Error</h3>
                    <p>Our system returned status {response.status_code}. Please try again or contact support.</p>
                </div>
                """, unsafe_allow_html=True)

        except requests.exceptions.ConnectionError:
            st.markdown("""
            <div class="error-card">
                <div class="icon">✕</div>
                <h3>Connection Error</h3>
                <p>Unable to reach our submission system. Please verify your connection and try again.</p>
            </div>
            """, unsafe_allow_html=True)
        except Exception as e:
            st.markdown(f"""
            <div class="error-card">
                <div class="icon">✕</div>
                <h3>Unexpected Error</h3>
                <p>{str(e)}</p>
            </div>
            """, unsafe_allow_html=True)

# --- Footer ---
st.markdown("""
<div class="footer-bar">
    <p><span class="footer-gold">◆</span>&ensp;Hilliard Realty Group&ensp;·&ensp;Trusted Since 2024&ensp;·&ensp;Jacksonville, FL&ensp;<span class="footer-gold">◆</span></p>
    <p style="margin-top:6px;opacity:0.6;">All submissions are confidential and securely processed.</p>
</div>
""", unsafe_allow_html=True)
