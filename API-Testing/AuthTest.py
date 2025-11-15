import json
import requests
import re


base_url="http://localhost:8000/api/v1"
register_endpoint=f"{base_url}/auth/register"
login_endpoint=f"{base_url}/auth/login"
mailpit_api_url = "http://localhost:8025/api/v1/messages"

def get_input():
    name=input("Enter name:")
    email=input("Enter email:")
    password=input("Enter password:")
    confirm_pw=input("Reenter password:")
    return name,email,password,confirm_pw

def test_registration(name,email,password,confirm_pw):
    data={
        "name":name,
        "email":email,
        "password":password,
        "password_confirmation": confirm_pw
    }
    header= {"Content-Type" : "application/json"}


    try:  
        response = requests.post(register_endpoint, json=data, headers=header)
        print(f"Registration Status Code: {response.status_code}")
        print(f"Registration Response: {response.json()}")
    
        if response.status_code == 201:
            print("Registration successful.")
            return True  # Registration successful, proceed with verification step
        else:
            print(" Registration failed:",response.json())
            return False  # Registration failed, skip login
    except Exception as e:
        print(e)
        return False


def test_login(email,password):
    data = {
        "email": email,
        "password": password
    }
    header = {"Content-Type": "application/json"}

    try:
        response = requests.post(login_endpoint, json=data, headers=header)
        print(f"Login Status Code: {response.status_code}")
        print(f"Login Response: {response.json()}")

        
        if response.status_code == 200:
            assert "access_token" in response.json(), "access_token not found in response"
            print(" Login successful!")
        else:
            print("Login failed:", response.json())
    except Exception as e:
        print(f" Error during login: {e}")




if __name__ == "__main__":
    name, email, password, confirm_pw = get_input()
    registered = test_registration(name, email, password, confirm_pw)

    if registered:
        input("\n Confirm email from mailpit, press ENTER to test login...")
        test_login(email, password)
    else:
         print("API Error")
    



