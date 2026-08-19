import streamlit as st
from ibm_watsonx_ai.foundation_models import ModelInference

# --- CONFIGURATION ---
API_KEY = "8VjId-uTAIZzjZMJyb7ICj1H9aQtyHNa5pwEnl9uHXcG"
PROJECT_ID = "679edef6-c719-48bb-9433-5bf2f8c49ae5"
MODEL_ID = "ibm/granite-4-h-small"

# --- AI FUNCTION ---
def get_ai_response(prompt):
    try:
        model = ModelInference(
            model_id=MODEL_ID,
            credentials={"apikey": API_KEY, "url": "https://eu-de.ml.cloud.ibm.com"},
            project_id=PROJECT_ID
        )
        response = model.generate_text(prompt=prompt)
        return response
    except Exception as e:
        return f"Error connecting to watsonx: {str(e)}"

# --- UI SETUP ---
st.set_page_config(page_title="Rural Healthcare Agent", layout="centered")
st.title("🏥 Clinical Triage & Health Agent")
st.markdown("**Challenge 19** | Smart Diagnosis & Medicine Management")

# --- SECTION 1: SYMPTOM TRIAGE ---
st.header("1. Clinical Symptom Analysis")
symptom_input = st.text_area(
    "Enter patient symptoms (Gujarati/Hindi/English):",
    "Mane chhelo 2 divas thi jhada ane ulti thay che ane chakkar ave che.",
    height=100
)

if st.button("Analyze Condition"):
    with st.spinner("Expert AI is diagnosing..."):
        prompt = f"""
        You are a qualified rural clinical healthcare doctor and triage agent.
        Analyze the following patient symptoms carefully: '{symptom_input}'

        CLINICAL PROTOCOL & GUIDELINES:
        - Dehydration / Diarrhea / Vomiting -> Recommend ORS (Oral Rehydration Salts) + Zinc supplements + fluids.
        - Cough / Cold / Allergy / Sore Throat -> Recommend Cetirizine / Antihistamine or Expectorant syrup.
        - Fever / Body Ache -> Recommend Paracetamol (PCM) with hydration and rest.
        - Acidity / Gastric Burning -> Recommend Antacids / Pantoprazole / Omeprazole.
        - Infection / Wounds / Severe Symptoms -> Recommend PHC Doctor consultation for targeted antibiotics/care.

        DO NOT prescribe only Paracetamol for every illness. Provide targeted, clinically sound advice.

        Output strictly in this clean text format:
        - Potential Condition: 
        - Severity (Low / Medium / High): 
        - Recommended Medicine / First-Aid: 
        - Action Plan (Home Care / Teleconsult / Immediate PHC Visit): 
        - Clinical Reason:
        """
        result = get_ai_response(prompt)
        st.success("Triage Analysis Complete:")
        st.markdown(result)

# --- SECTION 2: INVENTORY & FOLLOW-UP ---
st.header("2. Medicine Inventory & Follow-up Tracking")
if st.button("Check Inventory Status"):
    with st.spinner("Checking PHC medicine stock & schedule..."):
        prompt = """
        You are a PHC Resource Management Agent.
        Analyze the following data:
        Current Stock: Paracetamol: 15 units, Antibiotics (Amoxicillin): 2 units, ORS: 8 units, Antacids: 25 units, Zinc: 4 units.
        Scheduled Patients: Patient A (Day 2 follow-up for Fever), Patient B (Tomorrow follow-up for Diarrhea).

        Provide:
        1. CRITICAL STOCK ALERTS (Medicines with less than 5 units).
        2. RESTOCK RECOMMENDATIONS.
        3. FOLLOW-UP SCHEDULE for the next 48 hours.
        """
        stock_result = get_ai_response(prompt)
        st.info("Inventory & Follow-up Report:")
        st.markdown(stock_result)