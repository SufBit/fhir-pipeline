import requests

def list_patients() -> str:
    """Get all patients from the patient API, with id, family name, gender and birth date."""
    response = requests.get("http://127.0.0.1:8000/patients", timeout=10)
    response.raise_for_status()
    return response.text

def count_patients() -> int:
    """Return the number of patients in the patient database."""
    response = requests.get("http://127.0.0.1:8000/patients", timeout=10)
    response.raise_for_status()
    return len(response.json())