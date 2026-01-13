import requests
import os
from dotenv import load_dotenv
import webbrowser

STRAVA_TOKEN_URL="https://www.strava.com/api/v3/oauth/token"
STRAVA_AUTORIZATION_URL="https://www.strava.com/oauth/authorize"

# How does the access work (from strava api documentation)
#   1. Click for log in in the app
#   2. Redirection to OAuth page
#   3. Authorization given by the user
#   4. Redirection to proper URL of the application
#   5. Obtained code and scope for the user
#   6. Check for required scopes
#   7. Request to exchange authorization code for
#      short lived acces token
#   8. Obtained a refresh token, access token, and
#      access token expiration date
#   9. Now you can do calls for data

# Function to ask authorization
def ask_authorization():

    load_dotenv()

    strava_client_id = os.getenv('STRAVA_CLIENT_ID')

    params = {
        "client_id": strava_client_id,
        "redirect_uri": "http://localhost:3000",
        "response_type": "code",
        "approval_prompt": "auto",
        "scope": "activity:read",

    }

    print("CLIENT_ID")
    print(strava_client_id)

    res = requests.get(STRAVA_AUTORIZATION_URL, params = params)

    webbrowser.open("https://www.strava.com/oauth/authorize?client_id=191290&response_type=code&redirect_uri=http://localhost:3000&approval_prompt:auto&scope=activity:read")

# Function to get the token

def code_to_token(code: str):
    payload = {
        "client_id": os.getenv("STRAVA_CLIENT_ID"),
        "client_secret": os.getenv("STRAVA_CLIENT_SECRET"),
        "code": code,
        "grant_type": "authorization_code",
    }
    res = requests.post(STRAVA_TOKEN_URL, data = payload)

    print(res.json())

def main():

    code = ask_authorization()

    code_to_token(code)

if __name__ == "__main__":
    main()



