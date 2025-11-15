# File: test_api.py
import pytest
import requests
import re
import time

# Configuration
Base_url = "http://localhost:8000"  # Laravel app URL (will adjust it later)
Mailpit_url = "http://localhost:8025"  # Mailpit URL (default for Docker)

#Function to retrieve 2FA code from Mailpit
def get_2fa_code_from_email(email):
    time.sleep(5)  # Waiting for email in mailbox
    url=Mailpit_url+"/api/messages"
    response = requests.get(url) #GET request to get details from Mailpit
    messages = response.json()
    
    for message in messages["messages"]:
        email_details = requests.get(f"{Mailpit_url}/api/v1/message/{message['ID']}")
        email_data = email_details.json()
        
        if email_data["To"][0]["Address"] == email:
            email_body = email_data["Text"]
            match = re.search(r"\b\d{6}\b", email_body)  # Extract 6-digit code from RE(Rehgular Expression Package)
            if match:
                return match.group(0)
    return None

# Logging with 2FA
def test_login_with_2fa():
    #  Initiate login
    data= {"email": "abc@example.com", "password": "admin@123"}
    response = requests.post(f"{Base_url}/api/auth/login", json=data)
    
    assert response.status_code == 200         #Ensuring status code is 200Ok
    assert "message" in response.json()
    assert response.json()["message"] == "2FA required"  # Will adjust based on actual response
    
    # Getting 2FA code from email
    code = get_2fa_code_from_email("testuser@example.com")
    assert code is not None, "Failed to retrieve 2FA code"
    
    # Verifying 2FA code
    headers = {"Authorization": f"Bearer {response.json().get('token')}"}  #Authentication like in Postman in Key:Value format
    verify_data= {"token": code}
    verify_response = requests.post(f"{Base_url}/api/auth/2fa/verify", json=verify_data, headers=headers)
    
    assert verify_response.status_code == 200
    assert "message" in verify_response.json()
    assert verify_response.json()["message"] == "2FA verified successfully"  # Adjusting based on actual response
    
    return headers["Authorization"]  # Returning token for other tests

def test_wrong_password(base_url):
    data = {"email": "abc@example.com", "password": "wrongpass"}
    response = requests.post(f"{base_url}/api/auth/login", json=data)
    assert response.status_code == 401  # Unauthorized
    assert "invalid" in response.json()["message"].lower()  # Expect an error message

def test_invalid_2fa_code(base_url, auth_headers):
    data = {"email": "abc@example.com", "password": "admin@123"}
    response = requests.post(f"{base_url}/api/auth/login", json=data)
    auth_headers["Authorization"] = f"Bearer {response.json().get('token')}"
    
    verify_data = {"token": "123456"}  # Putting Wrong code
    verify_response = requests.post(f"{base_url}/api/auth/2fa/verify", json=verify_data, headers=auth_headers)
    assert verify_response.status_code == 401  # Unauthorized Response Code
    assert "invalid" in verify_response.json()["message"].lower()

# Run with: pytest test_api.py -v