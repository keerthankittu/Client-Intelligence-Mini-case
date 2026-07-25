import streamlit as st

# ==========================================
# 1. UI STATE MANAGEMENT & DATA
# ==========================================
if "review_status" not in st.session_state:
    st.session_state.review_status = {}

def set_status(metric_name, status):
    st.session_state.review_status[metric_name] = status

mock_llm_response = {
    "weekly_summary": "The client experienced a highly stressful week due to work politics and a hectic school schedule, resulting in severe fatigue and skipped meals. However, by Day 8, energy and sleep improved significantly, and water/step tracking remained consistent.",
    "metrics": {
        "Nutrition": {
            "value": "Skipping meals/eating too little; low protein intake.",
            "data_type": "Client-Reported",
            "evidence_quote": "eating almost half of what I used to eat... I am not getting enough time to plan meals."
        },
        "Exercise": {
            "value": "Consistent daily movement; steps ranging 4,500 to 8,000.",
            "data_type": "Client-Reported",
            "evidence_quote": "Steps around 8,000. Did 30 minutes exercise."
        },
        "Sleep": {
            "value": "Started poor (5-5.5 hrs), ended well (8 hrs).",
            "data_type": "Client-Reported",
            "evidence_quote": "Slept better last night, around 8 hours."
        },
        "Water_Intake": {
            "value": "Excellent adherence, hitting 3.5 to 4 liters.",
            "data_type": "Client-Reported",
            "evidence_quote": "Water around 3.5 litres."
        },
        "Symptoms": {
            "value": "Persistent acidity, bloating, and extreme fatigue.",
            "data_type": "Client-Reported",
            "evidence_quote": "Still having acidity and bloating... head went down on the table and I actually slept for a few seconds."
        }
    },
    "risk_management": {
        "attention_flags": [
            {"flag": "Severe Exhaustion / Burnout", "severity": "High", "evidence": "During a meeting today I was so tired that my head went down on the table and I actually slept for a few seconds."}
        ],
        "recommended_action": "Prioritize a highly simplified, practical meal prep strategy that fits the school schedule to prevent skipped meals. Monitor work stress closely."
    }
}

# ==========================================
# 2. THE SIMPLE, NATIVE UI
# ==========================================
st.set_page_config(page_title="FUME | Coach Dashboard", layout="wide")

st.title("FUME Client Intelligence")
st.markdown("**Client: Alex M. | Week Review (Days 1-8)**")
st.divider()

col1, col2 = st.columns([2, 1])

with col2:
    st.subheader("Transcript Log")
    transcript_text = """Day 1
Client: Good morning. Slept only around 5 hours last night...
[... Transcript Days 1-6 ...]
Day 7
Client: Had a very hectic day today. There is a lot of office pressure and politics going on. During a meeting today I was so tired that my head went down on the table and I actually slept for a few seconds. Feeling very low.
Day 8
Client: Slept better last night, around 8 hours. Energy feels much better today. Water around 3.5 litres. Did 30 minutes exercise. Steps around 8,000."""
    st.text_area("Transcript View", transcript_text, height=500, disabled=True)

with col1:
    st.info(f"**Weekly Summary:** {mock_llm_response['weekly_summary']}")
    
    st.subheader("📊 Metrics Review")
    
    for metric, data in mock_llm_response["metrics"].items():
        with st.expander(f"{metric}: {data['value']}", expanded=True):
            
            # Simple bold text for data type and quote
            st.markdown(f"**Type:** {data['data_type']}")
            st.markdown(f"> *\"{data['evidence_quote']}\"*")
            
            # Action Buttons
            current_status = st.session_state.review_status.get(metric, "Pending")
            
            if current_status == "Pending":
                c1, c2 = st.columns([1, 1])
                c1.button("✅ Approve", key=f"app_{metric}", on_click=set_status, args=(metric, "Approved"), use_container_width=True)
                c2.button("❌ Reject", key=f"rej_{metric}", on_click=set_status, args=(metric, "Rejected"), use_container_width=True)
            else:
                st.markdown(f"Status: **{current_status}**")
                st.button("Undo", key=f"undo_{metric}", on_click=set_status, args=(metric, "Pending"))

    st.subheader("⚠️ Risk & Action")
    
    # Native Streamlit error box for high risk
    for flag in mock_llm_response["risk_management"]["attention_flags"]:
        st.error(f"**{flag['severity']} Severity Risk:** {flag['flag']}\n\n**Evidence:** *\"{flag['evidence']}\"*")
    
    # Native Streamlit success box for recommendations
    st.success(f"**Recommended Action:** {mock_llm_response['risk_management']['recommended_action']}")