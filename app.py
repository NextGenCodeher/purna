import streamlit as st
import pandas as pd
import math

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="BioMatch AI | Hospital Match Engine",
    page_icon="🏥",
    layout="wide"
)

# --- PROFESSIONAL THEMING (ORGAN INDIA ACCENTS) ---
st.markdown("""
    <style>
    .main { background-color: #f8fafc; }
    .stButton>button { 
        background-color: #00A29E; color: white; border-radius: 8px; 
        width: 100%; height: 3em; font-weight: bold; border: none;
    }
    .metric-card {
        background: white; padding: 20px; border-radius: 15px;
        border: 1px solid #e2e8f0; text-align: center;
    }
    .status-pass { color: #10b981; font-weight: bold; }
    .status-fail { color: #ef4444; font-weight: bold; }
    </style>
    """, unsafe_allow_html=True)

# --- LOGIC CONFIGURATION ---
ABO_MAP = {
    'O': ['O', 'A', 'B', 'AB'],
    'A': ['A', 'AB'],
    'B': ['B', 'AB'],
    'AB': ['AB']
}
ORGAN_TIME_LIMITS = {
    'Heart': 6, 'Lung': 6, 'Liver': 12, 'Kidney': 24
}

# --- HEADER SECTION ---
st.title("🏥 BioMatch AI: Decision Support System")
st.markdown("### National Organ Allocation & Ethical Compliance Engine")
st.info("Authorized Access Only: Hospital Portal V4.2")

# --- SIDEBAR: DONOR DATA ENTRY ---
with st.sidebar:
    st.header("👤 Donor Profile")
    d_name = st.text_input("Donor ID", "Donor #8821")
    d_type = st.selectbox("Donor Type", ["Deceased", "Living"])
    d_organ = st.selectbox("Organ Available", ["Kidney", "Liver", "Heart", "Lung"])
    d_blood = st.selectbox("Blood Group", ["O", "A", "B", "AB"])
    
    st.divider()
    st.subheader("Clinical Clearances")
    d_hiv = st.checkbox("HIV/HepB Negative", value=True)
    d_consent = st.checkbox("Legal Consent Verified", value=True)
    d_voluntary = st.checkbox("Non-Commercial Verification", value=True)

# --- MAIN PANEL: RECIPIENT SELECTION ---
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("🏥 Potential Recipients")
    # Professional Data Simulation
    recipient_data = {
        "Name": ["Sarah Johnson", "Amit Shah", "Priya K.", "Robert M."],
        "Blood Group": ["A", "O", "B", "A"],
        "MELD Score": [28, 35, 12, 22],
        "Distance (km)": [45, 120, 10, 300],
        "Social Stability": [True, True, True, False]
    }
    df = pd.DataFrame(recipient_data)
    
    selected_recipient_name = st.selectbox("Select Recipient to Evaluate", df["Name"])
    r_details = df[df["Name"] == selected_recipient_name].iloc[0]

with col2:
    st.subheader("📊 Evaluation Summary")
    st.write(f"**Evaluating Match Between:**")
    st.write(f"Donor ({d_blood}) ➡️ {selected_recipient_name} ({r_details['Blood Group']})")

# --- THE MATCHING ENGINE (V4 LOGIC) ---
st.divider()

# 1. Hard Gates (Pass/Fail)
is_viable = True
errors = []

if r_details['Blood Group'] not in ABO_MAP.get(d_blood, []):
    is_viable = False
    errors.append("Incompatible Blood Type")

if not (d_hiv and d_consent and d_voluntary):
    is_viable = False
    errors.append("Legal/Ethical Clearances Missing")

if not r_details['Social Stability']:
    is_viable = False
    errors.append("Psychosocial Criteria Not Met")

# 2. Results Rendering
if not is_viable:
    st.error("### ❌ Match Excluded")
    for err in errors:
        st.write(f"⚠️ **{err}**")
    st.warning("This pair does not meet NOTTO regulatory guidelines.")
else:
    # Calculate Score
    urgency_score = round(((r_details['MELD Score'] - 6) / 34) * 50)
    
    transport_hours = r_details['Distance (km)'] / 50
    logistics_score = 50 if transport_hours < (ORGAN_TIME_LIMITS[d_organ] * 0.5) else 20
    
    total_score = urgency_score + logistics_score

    st.success(f"### ✅ Compliance Passed: {total_score}% Compatibility")
    
    res_col1, res_col2, res_col3 = st.columns(3)
    with res_col1:
        st.metric("Medical Urgency", f"{urgency_score}/50")
    with res_col2:
        st.metric("Logistics/Ischemia", f"{logistics_score}/50")
    with res_col3:
        st.metric("Est. Graft Survival", "84%")

    # Advanced Visualization
    st.progress(total_score / 100)
    
    st.markdown(f"""
    <div style="background: white; padding: 20px; border-radius: 10px; border-left: 5px solid #00A29E;">
        <strong>Clinical Recommendation:</strong> This match is highly viable. 
        Estimated transport time for the <b>{d_organ}</b> is <b>{transport_hours:.1f} hours</b>.
    </div>
    """, unsafe_allow_html=True)

    if st.button("🚀 Notify Transplant Surgeons"):
        st.balloons()
        st.toast("Notifications sent to surgical teams!", icon="✅")
