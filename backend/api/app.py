from fastapi import FastAPI
from dotenv import load_dotenv
import os
import webbrowser

STRAVA_TOKEN_URL="https://www.strava.com/api/v3/oauth/token"
STRAVA_AUTORIZATION_URL="https://www.strava.com/oauth/authorize"

app = FastAPI()

@app.get("/authorize")
async def authorization():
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

    print(res)
    return res

