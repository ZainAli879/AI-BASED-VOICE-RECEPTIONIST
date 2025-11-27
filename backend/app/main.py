import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from livekit import api
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# Allow CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/token")
async def get_token(room_name: str = "reception-room", participant_name: str = "user"):
    api_key = os.getenv("LIVEKIT_API_KEY")
    api_secret = os.getenv("LIVEKIT_API_SECRET")

    if not api_key or not api_secret:
        raise HTTPException(status_code=500, detail="LiveKit credentials not configured")

    # Compatible AccessToken usage for current livekit-api version
    # Create token with key/secret, then apply identity & grants fluently
    token = (
        api.AccessToken(api_key, api_secret)
        .with_identity(participant_name)
        .with_grants(api.VideoGrants(room_join=True, room=room_name))
    )

    return {"token": token.to_jwt(), "url": os.getenv("LIVEKIT_URL")}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
