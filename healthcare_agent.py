import json
import requests

# Aapki watsonx credentials aur details
API_KEY = "8VjId-uTAIZzjZMJyb7ICj1H9aQtyHNa5pwEnl9uHXcG"
PROJECT_ID = "679edef6-c719-48bb-9433-5bf2f8c49ae5"
URL = "https://eu-de.ml.cloud.ibm.com/ml/v1/text/generation?version=2023-05-29"
MODEL_ID = "ibm/granite-4-h-small"

print("Generating IAM Access Token...")
token_url = "https://iam.cloud.ibm.com/identity/token"
token_headers = {"Content-Type": "application/x-www-form-urlencoded"}
token_data = {
    "grant_type": "urn:ibm:params:oauth:grant-type:apikey",
    "apikey": API_KEY,
}

token_response = requests.post(
    token_url, headers=token_headers, data=token_data
)
access_token = token_response.json().get("access_token")

if not access_token:
    print(
        "Token generation failed! Please check your API key.",
        token_response.text,
    )
else:
    print("Token generated successfully!\n")

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": f"Bearer {access_token}",
    }

    # Rural & Tribal Healthcare Triage Agent Prompt
    patient_input = (
        "Mane chhelo 3 divas thi khub tap ave chhe ane hath-pag dukhe chhe."
    )

    prompt_text = f"""
    You are an AI Triage Agent for rural and tribal healthcare (Challenge 19). 
    CRITICAL: Do not write any code, scripts, or programming syntax. Only output plain text in the exact format specified below.
    
    Analyze the following patient input, classify the severity (Low, Medium, High), 
    and recommend whether a teleconsultation or immediate PHC visit is needed.
    
    Patient Input (Gujarati/Dialect context): {patient_input}
    
    Output Format:
    - Severity: 
    - Recommended Action: 
    - Reason:
    """

    payload = {
        "model_id": MODEL_ID,
        "input": prompt_text,
        "project_id": PROJECT_ID,
        "parameters": {
            "max_new_tokens": 250,
            "temperature": 0.3,
        },
    }

    print("Sending request to watsonx (Granite model)...")
    response = requests.post(URL, headers=headers, json=payload)

    if response.status_code == 200:
        result = response.json()
        print("\n--- Healthcare Agent Triage Output ---")
        print(result["results"][0]["generated_text"])
    else:
        print(f"Error ({response.status_code}):", response.text)