import requests

# ── watsonx credentials (shared with healthcare_agent.py) ──────────────────
API_KEY    = "8VjId-uTAIZzjZMJyb7ICj1H9aQtyHNa5pwEnl9uHXcG"
PROJECT_ID = "679edef6-c719-48bb-9433-5bf2f8c49ae5"
URL        = "https://eu-de.ml.cloud.ibm.com/ml/v1/text/generation?version=2023-05-29"
MODEL_ID   = "ibm/granite-4-h-small"


def get_access_token() -> str:
    """Exchange IBM API key for a short-lived IAM bearer token."""
    print("Generating IAM Access Token...")
    response = requests.post(
        "https://iam.cloud.ibm.com/identity/token",
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        data={
            "grant_type": "urn:ibm:params:oauth:grant-type:apikey",
            "apikey": API_KEY,
        },
    )
    token = response.json().get("access_token")
    if not token:
        raise RuntimeError(
            f"Token generation failed! Response: {response.text}"
        )
    print("Token generated successfully!\n")
    return token


def run_medicine_tracking_agent(inventory: str, patient_list: str) -> str:
    """
    Send inventory + patient data to the Granite model and return the
    plain-text medicine tracking report.

    Parameters
    ----------
    inventory    : comma-separated medicine counts
                   e.g. "Paracetamol: 10, Antibiotics: 2, ORS: 50"
    patient_list : comma-separated follow-up entries
                   e.g. "Patient A (needs follow-up in 2 days), Patient B (needs follow-up in 5 days)"
    """
    access_token = get_access_token()

    prompt_text = f"""
You are an AI Medicine Tracking Agent for a Primary Health Centre (PHC).
CRITICAL: Do not write any code, scripts, or programming syntax. Only output plain text in the exact format specified below.

You are given:
1. Current Inventory: {inventory}
2. Patient Follow-up List: {patient_list}

Your tasks:
A. Review the inventory. For every medicine whose quantity is below 5 units, raise a STOCK ALERT.
B. From the patient list, identify patients who need a follow-up within the next 3 days and list them as the Follow-up Schedule.

Output Format (plain text only — no code, no bullet symbols from code, use the headers exactly as shown):

STOCK ALERTS:
<List each low-stock medicine and its current quantity. If none are low, write "No stock alerts.">

FOLLOW-UP SCHEDULE (Next 3 Days):
<List each patient who needs a follow-up within 3 days, including the day number. If none, write "No follow-ups in the next 3 days.">

RECOMMENDATIONS:
<Brief plain-text suggestions for restocking and patient care priorities.>
"""

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": f"Bearer {access_token}",
    }

    payload = {
        "model_id": MODEL_ID,
        "input": prompt_text,
        "project_id": PROJECT_ID,
        "parameters": {
            "max_new_tokens": 400,
            "temperature": 0.2,
        },
    }

    print("Sending request to watsonx (Granite model)...")
    response = requests.post(URL, headers=headers, json=payload)

    if response.status_code == 200:
        return response.json()["results"][0]["generated_text"]
    else:
        raise RuntimeError(
            f"watsonx API error ({response.status_code}): {response.text}"
        )


# ── Sample test execution ───────────────────────────────────────────────────
if __name__ == "__main__":
    sample_inventory    = "Paracetamol: 10, Antibiotics: 2, ORS: 50"
    sample_patient_list = (
        "Patient A (needs follow-up in 2 days), "
        "Patient B (needs follow-up in 5 days)"
    )

    print("=== Medicine Tracking Agent — PHC ===\n")
    print(f"Inventory     : {sample_inventory}")
    print(f"Patient List  : {sample_patient_list}\n")

    report = run_medicine_tracking_agent(sample_inventory, sample_patient_list)

    print("\n--- Medicine Tracking Report ---")
    print(report)
