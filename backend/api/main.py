from fastapi import FastAPI
from dotenv import load_dotenv
from fastapi.responses import RedirectResponse
import os
import requests
import webbrowser
import json
from fastapi.middleware.cors import CORSMiddleware

STRAVA_TOKEN_URL="https://www.strava.com/api/v3/oauth/token"
STRAVA_AUTHORIZATION_URL="https://www.strava.com/oauth/authorize"

STRAVA_BASE_URL="https://www.strava.com/api/v3"

APP_URL = "http://localhost:3000"

app = FastAPI()

origins = [
'*']

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"wela":"Hello"}

@app.get("/authorization")
async def authorization():
    load_dotenv()

    strava_client_id = os.getenv('STRAVA_CLIENT_ID')

    url = ( STRAVA_AUTHORIZATION_URL +
        "?client_id=" + strava_client_id +
        "&redirect_uri=http://localhost:8000/callback" +
        "&response_type=code" +
        "&approval_prompt=auto" +
        "&scope=activity:read"
    )

    return RedirectResponse(url)

@app.get("/callback")
async def code_to_token(state: str, code:str, scope: str):

    # I load the sensible data from the .env file
    load_dotenv()

    strava_client_id = os.getenv('STRAVA_CLIENT_ID')
    strava_client_secret = os.getenv('STRAVA_CLIENT_SECRET')

    # I need to setup my payload
    payload = {
        "client_id": strava_client_id,
        "client_secret": strava_client_secret,
        "code": code,
        "grant_type": "authorization_code"
    }

    # I do the request
    res = requests.post(STRAVA_TOKEN_URL, data = payload)

    tokens = res.json()

    data = {
        'access_token': tokens["access_token"],
        'expires_at': tokens["expires_at"],
        'expires_in': tokens["expires_in"],
        'refresh_token':  tokens["refresh_token"],
    }

    with open('data.json', 'w') as f:
        json.dump(data, f)

    # I need to redirect to my frontend page

    return RedirectResponse(APP_URL)

@app.get("/athlete")
async def get_athlete():

    with open('data.json', 'r') as f:
        output = json.load(f)

    access_token = output['access_token']

    res = requests.get(
        STRAVA_BASE_URL + "/athlete",
        headers={"Authorization": f"Bearer {access_token}"}
    )

    return res.json()

@app.get("/activities")
async def get_stats():

    athlete = await get_athlete()

    athlete_id = athlete["id"]

    with open('data.json', 'r') as f:
        output = json.load(f)

    access_token = output['access_token']

    res = requests.get(
        STRAVA_BASE_URL + "/athletes/" + str(athlete_id)+ "/stats",
        headers={"Authorization": f"Bearer {access_token}"}
    )

    print(res.json())

