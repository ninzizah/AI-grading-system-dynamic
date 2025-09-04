from dotenv import load_dotenv
import os
import requests

load_dotenv()

# Replace this with your API endpoint if different
BASE_URL = "http://127.0.0.1:5000/api/grading"

# Example student submission
student_submission = {
    "student_name": "Alice",
    "subject": "Mathematics",
    "answers": [
        {"question": "What is 2+2?", "answer": "4"},
        {"question": "Solve 5*3", "answer": "15"},
        {"question": "Explain Pythagoras theorem", "answer": "Triangle relation"}
    ]
}

# Send submission to grading endpoint
response = requests.post(BASE_URL, json=student_submission)
if response.status_code == 200:
    grading_result = response.json()
    print("✅ Grading Result:")
    print(grading_result)
else:
    print("❌ Error:", response.status_code, response.text)
